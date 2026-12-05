# Biko Markets OS: Phase 0 + Phase 1 scaffold (single file)

Every file in the project, in order. Copy each section to the path in its heading.

## `.env.example`

```
VITE_GATEWAY_URL=http://localhost:8787
VITE_AUTH_AUTHORITY=https://auth.example.com
VITE_APP_ENV=development
VITE_FEATURE_TIER2_APPROVALS=false
VITE_FEATURE_SOCIAL_DRAFTS=false

# No secrets belong in the VITE_ block. Ads OAuth, HubSpot tokens and LLM keys live on the gateway.

# Bot only (bot/.env, never shipped to the browser)
# BOT_TOKEN=
# GATEWAY_URL=http://localhost:8787
# BOT_SERVICE_TOKEN=

```

## `README.md`

```markdown
# Biko Markets OS: Web & Telegram

The single internal operating system for Biko Markets. One gateway, one domain model, two clients:

- **Web app** (`src/`): depth. Strategy, finance, pipeline, reports, settings.
- **Telegram** (`bot/` + Mini App at `/tg/*`): presence. Approvals, alerts, quick lookups, time logging.

Full spec: `Biko_Markets_OS_Final_Handoff.md` (v1.1).

## Status: Phase 0 + Phase 1 scaffold

Included:

- Dual shell: `WebShell` (23 module routes, role-filtered nav) and `TelegramShell` (5 tabs under `/tg/*`).
- RBAC matrix per role per module (`src/app/roles.ts`), enforced in the UI mirror; the gateway remains authoritative.
- zod contracts for every entity in the spec (`src/shared/contracts/`); every gateway response is parsed.
- Single fetch wrapper (`src/shared/api/gateway.ts`) and TanStack Query hooks.
- MSW fixtures and handlers so the app runs with no backend.
- One notification spec rendered by three renderers (web toast, Telegram text, Mini App card).
- grammY bot with `/start`, `/pulse`, `/approvals`, `/help`, inline approve/reject/snooze, and force-reply rejection reasons. Phase 2+ commands answer with the phase they ship in.

Not yet built (Phase 1 feature folders and later): per-module UIs, SSE live sync, desktop/mobile component variants, the Pulse/Approvals/Queue/Clients/Me Mini App screens (currently stubs), and the T3 two-step confirm flow.

## Run it

```bash
npm install
cp .env.example .env
npm run dev          # http://localhost:5173 (MSW serves fixtures in dev)
npm run typecheck
npm run lint
npm test

cd bot && npm install && BOT_TOKEN=... npm start
```

Mini App: `http://localhost:5173/tg/pulse`.

## Open points

1. **Bot identity to the gateway.** The spec says the bot sends `X-Telegram-Init-Data`, but chat commands have no Mini App initData. The bot sends `X-Telegram-User-Id` plus a service bearer token; the gateway must resolve that through `LinkedSession`. Confirm this contract with the gateway team.
2. **Snooze type.** The bot snoozes `approval_t2` by default. Confirm the right notification type to snooze per recommendation.
3. **Shared contracts.** `bot/` imports `src/shared/contracts` directly. Move contracts to a workspace package before the bot ships separately.
4. **Auth.** `session.ts` uses a dev default role (`owner`). Replace with Biko SSO / Okta / Google before any real use.

```

## `bot/package.json`

```json
{
  "name": "biko-markets-bot",
  "private": true,
  "version": "1.1.0",
  "type": "module",
  "scripts": {
    "dev": "tsx watch src/index.ts",
    "start": "tsx src/index.ts",
    "typecheck": "tsc --noEmit"
  },
  "dependencies": {
    "grammy": "1.33.0",
    "zod": "3.23.8"
  },
  "devDependencies": {
    "tsx": "4.19.2",
    "typescript": "5.7.2",
    "@types/node": "22.10.2"
  }
}

```

## `bot/src/auth/initData.ts`

```ts
import { createHmac, timingSafeEqual } from 'node:crypto';

// Validates Telegram WebApp initData per Telegram's HMAC-SHA256 scheme.
// The gateway repeats this check on every request; the bot does it too for its own handlers.

export function validateInitData(initData: string, botToken: string, maxAgeSec = 86_400): boolean {
  const params = new URLSearchParams(initData);
  const hash = params.get('hash');
  if (!hash) return false;
  params.delete('hash');

  const dataCheckString = [...params.entries()]
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([k, v]) => `${k}=${v}`)
    .join('\n');

  const secret = createHmac('sha256', 'WebAppData').update(botToken).digest();
  const expected = createHmac('sha256', secret).update(dataCheckString).digest('hex');

  const a = Buffer.from(hash, 'hex');
  const b = Buffer.from(expected, 'hex');
  if (a.length !== b.length || !timingSafeEqual(a, b)) return false;

  const authDate = Number(params.get('auth_date') ?? 0);
  return Date.now() / 1000 - authDate <= maxAgeSec;
}

```

## `bot/src/callbacks/index.ts`

```ts
import type { Bot } from 'grammy';
import { z } from 'zod';
import { botGateway } from '../gateway/client';

// Inline button handlers: approve:<id>, reject:<id>, snooze:<id>.
// Reject asks for a reason with force-reply; every rejection is logged gateway-side.

const pendingRejects = new Map<number, string>(); // chatId → recommendationId

const ok = z.object({ ok: z.literal(true) });

export function registerCallbacks(bot: Bot): void {
  bot.callbackQuery(/^approve:(.+)$/, async (ctx) => {
    const id = ctx.match[1] ?? '';
    await botGateway({
      method: 'POST',
      path: '/telegram/action',
      body: { kind: 'approve', recommendationId: id },
      telegramUserId: ctx.from.id,
      schema: ok,
    });
    await ctx.answerCallbackQuery({ text: 'Approved' });
    await ctx.editMessageReplyMarkup({ reply_markup: undefined });
  });

  bot.callbackQuery(/^reject:(.+)$/, async (ctx) => {
    const id = ctx.match[1] ?? '';
    const chatId = ctx.chat?.id;
    if (chatId !== undefined) pendingRejects.set(chatId, id);
    await ctx.answerCallbackQuery();
    await ctx.reply('Why are you rejecting this? Reply with a reason (at least 3 characters).', {
      reply_markup: { force_reply: true },
    });
  });

  bot.callbackQuery(/^snooze:(.+)$/, async (ctx) => {
    const until = new Date(Date.now() + 60 * 60 * 1000).toISOString();
    await botGateway({
      method: 'POST',
      path: '/telegram/action',
      body: { kind: 'snooze', type: 'approval_t2', until },
      telegramUserId: ctx.from.id,
      schema: ok,
    });
    await ctx.answerCallbackQuery({ text: 'Snoozed for 1 hour' });
  });

  // Captures the reason typed after a reject prompt.
  bot.on('message:text', async (ctx, next) => {
    const chatId = ctx.chat.id;
    const id = pendingRejects.get(chatId);
    if (!id) return next();
    const reason = ctx.message.text.trim();
    if (reason.length < 3) return ctx.reply('Reason must be at least 3 characters. Try again.');
    pendingRejects.delete(chatId);
    await botGateway({
      method: 'POST',
      path: '/telegram/action',
      body: { kind: 'reject', recommendationId: id, reason },
      telegramUserId: ctx.from.id,
      schema: ok,
    });
    return ctx.reply('Rejected and logged.');
  });
}

```

## `bot/src/commands/index.ts`

```ts
import type { Bot, Context } from 'grammy';
import { InlineKeyboard } from 'grammy';
import { z } from 'zod';
import { botGateway } from '../gateway/client';
import { Pulse, Recommendation, ListOf } from '../../../src/shared/contracts/index.js';
import { renderApprovalMessage } from '../notifications/approval.js';

// Phase 1 commands are live: /start, /pulse, /approvals, /help.
// Phase 2+ commands are registered so the surface is complete, but they answer with the
// phase they belong to rather than failing silently.

const PHASE_STUBS: Record<string, string> = {
  client: 'Phase 3',
  queue: 'Phase 1 (Mini App)',
  log: 'Phase 2',
  ar: 'Phase 2',
  kill: 'Phase 4 (2FA required)',
  pause: 'Phase 4',
  settings: 'Phase 3',
};

export function registerCommands(bot: Bot): void {
  bot.command('start', async (ctx) => {
    const token = ctx.match?.trim();
    if (token) {
      await botGateway({
        method: 'POST',
        path: '/telegram/link',
        body: { token },
        telegramUserId: ctx.from?.id ?? 0,
        schema: z.object({ ok: z.literal(true) }),
      });
      return ctx.reply('Telegram linked to your Biko Markets account.');
    }
    return ctx.reply('Welcome to Biko Markets OS. Link your account from Web Settings → Connect Telegram.');
  });

  bot.command('help', (ctx) =>
    ctx.reply(
      [
        '/pulse — today’s numbers',
        '/approvals — decisions waiting for you',
        '/help — this list',
      ].join('\n'),
    ),
  );

  bot.command('pulse', async (ctx) => {
    const p = await botGateway({
      path: '/telegram/pulse',
      telegramUserId: ctx.from?.id ?? 0,
      schema: Pulse,
    });
    return ctx.reply(
      [
        `Revenue (month): ${p.revenueMonth.toLocaleString()}`,
        `Utilization: ${p.utilizationPct}%`,
        `At-risk clients: ${p.atRiskClients}`,
        `Pending approvals: ${p.pendingApprovals}`,
      ].join('\n'),
    );
  });

  bot.command('approvals', async (ctx) => {
    const list = await botGateway({
      path: '/telegram/approvals',
      telegramUserId: ctx.from?.id ?? 0,
      schema: ListOf(Recommendation),
    });
    if (list.length === 0) return ctx.reply('Nothing waiting for approval.');
    for (const rec of list) {
      await sendApproval(ctx, rec);
    }
    return undefined;
  });

  for (const [cmd, phase] of Object.entries(PHASE_STUBS)) {
    bot.command(cmd, (ctx) => ctx.reply(`/${cmd} ships in ${phase}.`));
  }
}

async function sendApproval(ctx: Context, rec: z.infer<typeof Recommendation>): Promise<void> {
  const keyboard = new InlineKeyboard()
    .text('✅ Approve', `approve:${rec.id}`)
    .text('❌ Reject', `reject:${rec.id}`)
    .row()
    .url('📊 Details', `https://t.me/bikomarkets_bot/app?startapp=${rec.id}`)
    .text('⏸ Snooze 1h', `snooze:${rec.id}`);
  await ctx.reply(renderApprovalMessage(rec), { reply_markup: keyboard });
}

export { sendApproval };

```

## `bot/src/gateway/client.ts`

```ts
import { z } from 'zod';

// Bot → gateway client. The bot never holds platform secrets; it only forwards identity.
// Chat commands carry the linked Telegram user id plus the bot's service token. The gateway
// resolves that to a TeamMember via LinkedSession and applies the same RBAC as web.

const BASE_URL = process.env.GATEWAY_URL ?? 'http://localhost:8787';
const SERVICE_TOKEN = process.env.BOT_SERVICE_TOKEN ?? '';

export class BotGatewayError extends Error {
  constructor(readonly status: number, message: string) {
    super(message);
  }
}

interface CallOpts<T> {
  method?: 'GET' | 'POST';
  path: string;
  body?: unknown;
  telegramUserId: number;
  initData?: string;
  schema: z.ZodType<T>;
}

export async function botGateway<T>(opts: CallOpts<T>): Promise<T> {
  const headers: Record<string, string> = {
    Accept: 'application/json',
    Authorization: `Bearer ${SERVICE_TOKEN}`,
    'X-Telegram-User-Id': String(opts.telegramUserId),
    'X-Request-Id': crypto.randomUUID(),
  };
  if (opts.initData) headers['X-Telegram-Init-Data'] = opts.initData;
  if (opts.body !== undefined) headers['Content-Type'] = 'application/json';

  const res = await fetch(`${BASE_URL}${opts.path}`, {
    method: opts.method ?? 'GET',
    headers,
    body: opts.body === undefined ? undefined : JSON.stringify(opts.body),
  });
  const json: unknown = await res.json().catch(() => null);
  if (!res.ok) throw new BotGatewayError(res.status, `Gateway ${res.status} on ${opts.path}`);
  return opts.schema.parse(json);
}

```

## `bot/src/index.ts`

```ts
import { Bot } from 'grammy';
import { registerCommands } from './commands/index';
import { registerCallbacks } from './callbacks/index';

const token = process.env.BOT_TOKEN;
if (!token) throw new Error('BOT_TOKEN is required');

const bot = new Bot(token);

registerCommands(bot);
registerCallbacks(bot);

bot.catch((err) => {
  console.error('Bot error', err.error);
});

await bot.start({
  onStart: (me) => console.log(`@${me.username} is running`),
});

```

## `bot/src/notifications/approval.ts`

```ts
import type { z } from 'zod';
import type { Recommendation } from '../../../src/shared/contracts/index.js';

// Approval message format from the spec, rendered from the Recommendation contract.
export function renderApprovalMessage(rec: z.infer<typeof Recommendation>): string {
  const unit = rec.expectedImpact.unit === 'percent' ? '%' : '';
  const sign = rec.expectedImpact.delta >= 0 ? '+' : '';
  const impact = `${sign}${rec.expectedImpact.delta}${unit} ${rec.expectedImpact.metric}`;
  const cost = rec.cost !== undefined ? ` · Cost: $${rec.cost.toLocaleString()}/mo` : '';
  return [
    `🚨 Approval needed — ${rec.riskTier}`,
    `Client: ${rec.clientId ?? '—'} · Agent: ${rec.agent}`,
    `Action: ${rec.action}`,
    `Impact: ${impact}`,
    `Confidence: ${rec.confidence.toFixed(2)}${cost}`,
    `Rationale: ${rec.rationale}`,
  ].join('\n');
}

```

## `bot/tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noEmit": true,
    "skipLibCheck": true,
    "types": ["node"]
  },
  "include": ["src", "../src/shared/contracts"]
}

```

## `eslint.config.js`

```javascript
import js from '@eslint/js';
import tseslint from 'typescript-eslint';

export default tseslint.config(
  { ignores: ['dist', 'bot'] },
  js.configs.recommended,
  ...tseslint.configs.recommendedTypeChecked,
  ...tseslint.configs.strictTypeChecked,
  {
    files: ['**/*.{ts,tsx}'],
    languageOptions: {
      parserOptions: {
        project: ['./tsconfig.json'],
        tsconfigRootDir: import.meta.dirname,
      },
    },
  },
);

```

## `index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Biko Markets OS</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>

```

## `package.json`

```json
{
  "name": "biko-markets-os",
  "private": true,
  "version": "1.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc --noEmit && vite build",
    "typecheck": "tsc --noEmit",
    "lint": "eslint .",
    "test": "vitest run"
  },
  "dependencies": {
    "@tanstack/react-query": "5.62.0",
    "react": "19.0.0",
    "react-dom": "19.0.0",
    "react-router-dom": "6.28.0",
    "zod": "3.23.8",
    "zustand": "5.0.2"
  },
  "devDependencies": {
    "@eslint/js": "9.17.0",
    "@playwright/test": "1.49.1",
    "@testing-library/react": "16.1.0",
    "@types/react": "19.0.1",
    "@types/react-dom": "19.0.1",
    "@vitejs/plugin-react": "4.3.4",
    "eslint": "9.17.0",
    "msw": "2.6.8",
    "typescript": "5.7.2",
    "typescript-eslint": "8.18.0",
    "vite": "6.0.5",
    "vitest": "2.1.8"
  }
}

```

## `src/app/ModulePage.tsx`

```tsx
import { canRead, canWrite, type Module } from './roles';
import { useSession } from './session';
import { usePulse } from '../shared/api/queries';

// Stub page for each module. Real module UIs land in their phase; this proves the
// route, the RBAC gate and a live data read.

export function ModulePage({ module, title }: { module: Module; title: string }) {
  const role = useSession((s) => s.role);
  const pulse = usePulse();

  if (!canRead(role, module)) {
    return (
      <section>
        <h1>{title}</h1>
        <p>Your role does not have access to this module.</p>
      </section>
    );
  }

  return (
    <section>
      <h1>{title}</h1>
      <p>
        Access: {canWrite(role, module) ? 'read + write' : 'read only'} · role: {role}
      </p>
      {module === 'command' && (
        <dl>
          <dt>Revenue (month)</dt>
          <dd>{pulse.data ? pulse.data.revenueMonth.toLocaleString() : '…'}</dd>
          <dt>Utilization</dt>
          <dd>{pulse.data ? `${pulse.data.utilizationPct}%` : '…'}</dd>
          <dt>At-risk clients</dt>
          <dd>{pulse.data?.atRiskClients ?? '…'}</dd>
          <dt>Pending approvals</dt>
          <dd>{pulse.data?.pendingApprovals ?? '…'}</dd>
        </dl>
      )}
    </section>
  );
}

```

## `src/app/layouts/TelegramShell.tsx`

```tsx
import { useEffect } from 'react';
import { NavLink, Outlet } from 'react-router-dom';
import { applyTelegramTheme, expandWebApp, getWebApp } from '../telegram/WebAppProvider';

// Mobile shell for the Telegram Mini App: five bottom-nav tabs.
const TABS = [
  { to: 'pulse', label: 'Pulse' },
  { to: 'approvals', label: 'Approvals' },
  { to: 'queue', label: 'Queue' },
  { to: 'clients', label: 'Clients' },
  { to: 'me', label: 'Me' },
] as const;

export function TelegramShell() {
  useEffect(() => {
    expandWebApp();
    applyTelegramTheme();
    getWebApp()?.BackButton.onClick(() => window.history.back());
  }, []);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', minHeight: '100dvh' }}>
      <main style={{ flex: 1, padding: 16, overflowX: 'hidden' }}>
        <Outlet />
      </main>
      <nav
        aria-label="Mini App tabs"
        style={{ display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', borderTop: '1px solid #8883' }}
      >
        {TABS.map((t) => (
          <NavLink key={t.to} to={t.to} style={{ textAlign: 'center', padding: 12 }}>
            {t.label}
          </NavLink>
        ))}
      </nav>
    </div>
  );
}

```

## `src/app/layouts/WebShell.tsx`

```tsx
import { NavLink, Outlet } from 'react-router-dom';
import { canRead, MODULES, type Module } from '../roles';
import { useSession } from '../session';

const LABELS: Record<Module, string> = {
  command: 'Command Center',
  clients: 'Clients',
  clientDetail: 'Client detail',
  engagements: 'Engagements',
  work: 'Work',
  campaigns: 'Campaigns',
  experiments: 'Experiments',
  agents: 'Agents',
  recommendations: 'Recommendations',
  approvals: 'Approvals',
  reports: 'Reports',
  pipeline: 'Pipeline',
  people: 'People',
  time: 'Time',
  billing: 'Billing',
  finance: 'Finance',
  knowledge: 'Knowledge',
  integrations: 'Integrations',
  guardrails: 'Guardrails',
  audit: 'Audit',
  decisions: 'Decisions',
  evals: 'Evals',
  settings: 'Settings',
};

const PATHS: Record<Module, string> = {
  command: '/',
  clients: '/clients',
  clientDetail: '/clients/dev-client',
  engagements: '/engagements',
  work: '/work',
  campaigns: '/campaigns',
  experiments: '/experiments',
  agents: '/agents',
  recommendations: '/recommendations',
  approvals: '/approvals',
  reports: '/reports',
  pipeline: '/pipeline',
  people: '/people',
  time: '/time',
  billing: '/billing',
  finance: '/finance',
  knowledge: '/knowledge',
  integrations: '/integrations',
  guardrails: '/guardrails',
  audit: '/audit',
  decisions: '/decisions',
  evals: '/evals',
  settings: '/settings',
};

export function WebShell() {
  const role = useSession((s) => s.role);
  const visible = MODULES.filter((m) => canRead(role, m) && m !== 'clientDetail');

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '220px 1fr', minHeight: '100vh' }}>
      <nav aria-label="Modules" style={{ padding: 16, borderRight: '1px solid #8883' }}>
        <strong>Biko Markets OS</strong>
        <ul style={{ listStyle: 'none', padding: 0, marginTop: 12 }}>
          {visible.map((m) => (
            <li key={m}>
              <NavLink to={PATHS[m]} end={m === 'command'}>
                {LABELS[m]}
              </NavLink>
            </li>
          ))}
        </ul>
      </nav>
      <main style={{ padding: 24 }}>
        <Outlet />
      </main>
    </div>
  );
}

```

## `src/app/providers.tsx`

```tsx
import { Component, type ReactNode, useEffect, useState } from 'react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

// QueryClient, Theme, Auth, ErrorBoundary. Auth is a session store today.

class ErrorBoundary extends Component<{ children: ReactNode }, { error: Error | null }> {
  state: { error: Error | null } = { error: null };

  static getDerivedStateFromError(error: Error) {
    return { error };
  }

  render() {
    if (this.state.error) {
      return (
        <div role="alert" style={{ padding: 24 }}>
          <h1>Something went wrong</h1>
          <p>{this.state.error.message}</p>
        </div>
      );
    }
    return this.props.children;
  }
}

function ThemeSync({ children }: { children: ReactNode }) {
  // Follows the system colour scheme; the Telegram shell overrides with themeParams.
  const [scheme, setScheme] = useState<'light' | 'dark'>(() =>
    window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light',
  );
  useEffect(() => {
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const onChange = (e: MediaQueryListEvent) => setScheme(e.matches ? 'dark' : 'light');
    mq.addEventListener('change', onChange);
    return () => mq.removeEventListener('change', onChange);
  }, []);
  useEffect(() => {
    document.documentElement.dataset.theme = scheme;
  }, [scheme]);
  return <>{children}</>;
}

export function Providers({ children }: { children: ReactNode }) {
  const [client] = useState(
    () =>
      new QueryClient({
        defaultOptions: { queries: { staleTime: 15_000, refetchOnWindowFocus: false } },
      }),
  );
  return (
    <ErrorBoundary>
      <QueryClientProvider client={client}>
        <ThemeSync>{children}</ThemeSync>
      </QueryClientProvider>
    </ErrorBoundary>
  );
}

```

## `src/app/roles.ts`

```ts
// RBAC matrix: per role, per module. Enforced at the gateway; mirrored here so the UI
// hides what a role cannot reach. Per-client scope is enforced at the gateway only.

export const ROLES = [
  'owner',
  'am',
  'strategist',
  'specialist',
  'designer',
  'finance',
  'freelancer',
  'client',
] as const;
export type Role = (typeof ROLES)[number];

export const MODULES = [
  'command',
  'clients',
  'clientDetail',
  'engagements',
  'work',
  'campaigns',
  'experiments',
  'agents',
  'recommendations',
  'approvals',
  'reports',
  'pipeline',
  'people',
  'time',
  'billing',
  'finance',
  'knowledge',
  'integrations',
  'guardrails',
  'audit',
  'decisions',
  'evals',
  'settings',
] as const;
export type Module = (typeof MODULES)[number];

export type Access = 'none' | 'read' | 'write';

type Matrix = Record<Role, Partial<Record<Module, Access>>>;

export const RBAC: Matrix = {
  owner: Object.fromEntries(MODULES.map((m) => [m, 'write'])) as Record<Module, Access>,
  am: {
    command: 'read',
    clients: 'read',
    clientDetail: 'write',
    engagements: 'read',
    work: 'read',
    campaigns: 'read',
    experiments: 'read',
    agents: 'read',
    recommendations: 'read',
    approvals: 'write',
    reports: 'write',
    pipeline: 'read',
    people: 'read',
    time: 'read',
    billing: 'read',
    finance: 'read',
    knowledge: 'read',
    integrations: 'read',
    guardrails: 'read',
    audit: 'read',
    decisions: 'read',
    evals: 'read',
  },
  strategist: {
    command: 'read',
    clients: 'read',
    clientDetail: 'read',
    work: 'read',
    campaigns: 'write',
    experiments: 'write',
    recommendations: 'read',
    approvals: 'write',
    reports: 'write',
    knowledge: 'read',
    decisions: 'write',
    evals: 'read',
  },
  specialist: {
    command: 'read',
    clientDetail: 'read',
    work: 'write',
    campaigns: 'read',
    experiments: 'read',
    agents: 'read',
    recommendations: 'read',
    approvals: 'write',
    time: 'write',
    knowledge: 'read',
  },
  designer: {
    command: 'read',
    clientDetail: 'read',
    work: 'write',
    approvals: 'read',
    knowledge: 'read',
  },
  finance: {
    command: 'read',
    clients: 'read',
    engagements: 'read',
    time: 'read',
    billing: 'write',
    finance: 'write',
    audit: 'read',
  },
  freelancer: {
    command: 'read',
    work: 'write',
    time: 'write',
  },
  client: {
    clientDetail: 'read',
    reports: 'read',
    approvals: 'write',
  },
};

export function accessFor(role: Role, module: Module): Access {
  return RBAC[role][module] ?? 'none';
}

export function canRead(role: Role, module: Module): boolean {
  return accessFor(role, module) !== 'none';
}

export function canWrite(role: Role, module: Module): boolean {
  return accessFor(role, module) === 'write';
}

```

## `src/app/router.tsx`

```tsx
import { createBrowserRouter, Navigate, RouterProvider, type RouteObject } from 'react-router-dom';
import { WebShell } from './layouts/WebShell';
import { TelegramShell } from './layouts/TelegramShell';
import { ModulePage } from './ModulePage';
import { MODULES, type Module } from './roles';

// 23 web modules, each stubbed as ModulePage until its phase lands.
const WEB_ROUTES: Record<Module, { path: string; title: string }> = {
  command: { path: '/', title: 'Command Center' },
  clients: { path: '/clients', title: 'Clients' },
  clientDetail: { path: '/clients/:id', title: 'Client detail' },
  engagements: { path: '/engagements', title: 'Engagements' },
  work: { path: '/work', title: 'Work' },
  campaigns: { path: '/campaigns', title: 'Campaigns' },
  experiments: { path: '/experiments', title: 'Experiments' },
  agents: { path: '/agents', title: 'Agents' },
  recommendations: { path: '/recommendations', title: 'Recommendations' },
  approvals: { path: '/approvals', title: 'Approvals' },
  reports: { path: '/reports', title: 'Reports' },
  pipeline: { path: '/pipeline', title: 'Pipeline' },
  people: { path: '/people', title: 'People' },
  time: { path: '/time', title: 'Time' },
  billing: { path: '/billing', title: 'Billing' },
  finance: { path: '/finance', title: 'Finance' },
  knowledge: { path: '/knowledge', title: 'Knowledge' },
  integrations: { path: '/integrations', title: 'Integrations' },
  guardrails: { path: '/guardrails', title: 'Guardrails' },
  audit: { path: '/audit', title: 'Audit' },
  decisions: { path: '/decisions', title: 'Decisions' },
  evals: { path: '/evals', title: 'Evals' },
  settings: { path: '/settings', title: 'Settings' },
};

const webChildren: RouteObject[] = MODULES.map((m) => ({
  path: WEB_ROUTES[m].path,
  element: <ModulePage module={m} title={WEB_ROUTES[m].title} />,
}));

// Mini App: five bottom-nav tabs, served under /tg/*.
const TG_TABS = ['pulse', 'approvals', 'queue', 'clients', 'me'] as const;

const tgChildren: RouteObject[] = [
  { index: true, element: <Navigate to="pulse" replace /> },
  ...TG_TABS.map((tab) => ({
    path: tab,
    element: <ModulePage module="command" title={`Mini App · ${tab}`} />,
  })),
];

const router = createBrowserRouter([
  {
    path: '/',
    element: <WebShell />,
    children: webChildren,
  },
  {
    path: '/tg',
    element: <TelegramShell />,
    children: tgChildren,
  },
]);

export function AppRouter() {
  return <RouterProvider router={router} />;
}

```

## `src/app/session.ts`

```ts
import { create } from 'zustand';
import type { Role } from './roles';

// Session state. Real auth (Biko SSO / Okta / Google) replaces the dev defaults in Phase 1.

interface SessionState {
  userId: string;
  role: Role;
  token: string | null;
  setSession: (s: { userId: string; role: Role; token: string | null }) => void;
}

export const useSession = create<SessionState>((set) => ({
  userId: 'dev-user',
  role: 'owner',
  token: null,
  setSession: (s) => set(s),
}));

```

## `src/app/telegram/WebAppProvider.ts`

```ts
// Thin wrapper over window.Telegram.WebApp. Every call is a no-op outside Telegram,
// so the Mini App route still renders in a normal browser during development.

export interface TgWebApp {
  initData: string;
  themeParams: Record<string, string>;
  colorScheme: 'light' | 'dark';
  expand: () => void;
  ready: () => void;
  BackButton: { onClick: (cb: () => void) => void; show: () => void; hide: () => void };
  HapticFeedback: { impactOccurred: (style: 'light' | 'medium' | 'heavy') => void };
  showConfirm: (message: string, cb: (ok: boolean) => void) => void;
}

declare global {
  interface Window {
    Telegram?: { WebApp?: TgWebApp };
  }
}

export function getWebApp(): TgWebApp | undefined {
  return window.Telegram?.WebApp;
}

export function expandWebApp(): void {
  const app = getWebApp();
  app?.ready();
  app?.expand();
}

// Maps Telegram themeParams onto CSS custom properties used by the design tokens.
export function applyTelegramTheme(): void {
  const app = getWebApp();
  if (!app) return;
  const root = document.documentElement;
  for (const [key, value] of Object.entries(app.themeParams)) {
    root.style.setProperty(`--tg-${key.replace(/_/g, '-')}`, value);
  }
  root.dataset.theme = app.colorScheme;
}

```

## `src/main.tsx`

```tsx
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { Providers } from './app/providers';
import { AppRouter } from './app/router';

async function bootstrap() {
  // Mock Service Worker serves fixtures in development. Run `npx msw init public --save` once.
  if (import.meta.env.DEV) {
    const { worker } = await import('./mocks/browser');
    await worker.start({ onUnhandledRequest: 'bypass' });
  }

  const root = document.getElementById('root');
  if (!root) throw new Error('Missing #root element');

  createRoot(root).render(
    <StrictMode>
      <Providers>
        <AppRouter />
      </Providers>
    </StrictMode>,
  );
}

void bootstrap();

```

## `src/mocks/browser.ts`

```ts
import { setupWorker } from 'msw/browser';
import { handlers } from './handlers';

export const worker = setupWorker(...handlers);

```

## `src/mocks/fixtures.ts`

```ts
// MSW fixtures. Shapes match src/shared/contracts exactly; handlers parse nothing,
// but the gateway client does, so a drifting fixture fails the app loudly in dev.

export const clients = [
  {
    id: 'acme-co',
    name: 'Acme Co',
    industry: 'Retail',
    status: 'active',
    brandKitId: 'bk-acme',
    healthScore: 82,
    ownerId: 'dev-user',
    retainer: 6500,
  },
  {
    id: 'northwind',
    name: 'Northwind Health',
    industry: 'Healthcare',
    status: 'active',
    brandKitId: 'bk-northwind',
    healthScore: 58,
    ownerId: 'dev-user',
    retainer: 9000,
  },
  {
    id: 'lumen-labs',
    name: 'Lumen Labs',
    industry: 'SaaS',
    status: 'prospect',
    brandKitId: 'bk-lumen',
    healthScore: 0,
    ownerId: 'dev-user',
  },
] as const;

export const engagements = [
  {
    id: 'eng-acme-1',
    clientId: 'acme-co',
    scope: 'Paid + lifecycle retainer',
    hoursAllocated: 60,
    hoursBurned: 48,
    monthlyFee: 6500,
    start: '2026-01-01T00:00:00.000Z',
  },
  {
    id: 'eng-northwind-1',
    clientId: 'northwind',
    scope: 'SEO + content retainer',
    hoursAllocated: 80,
    hoursBurned: 91,
    monthlyFee: 9000,
    start: '2026-03-01T00:00:00.000Z',
  },
] as const;

export const recommendations = [
  {
    id: 'rec_123',
    agent: 'paid',
    clientId: 'acme-co',
    title: 'Raise Google Ads daily budget',
    action: 'Raise Google Ads daily budget $400 → $550',
    rationale: 'CTR 3.1% (vs 1.9% target), 14d conv rate +22%.',
    expectedImpact: { metric: 'conversions', delta: 18, unit: 'percent' },
    cost: 4500,
    confidence: 0.78,
    riskTier: 'T2',
    requiresApproval: true,
    status: 'proposed',
    createdAt: '2026-12-02T08:00:00.000Z',
  },
  {
    id: 'rec_124',
    agent: 'seo',
    clientId: 'northwind',
    title: 'Fix 12 broken internal links',
    action: 'Publish redirect map for 12 broken internal links',
    rationale: 'Crawl found 12 4xx internal links on high-traffic pages.',
    expectedImpact: { metric: 'crawl_errors', delta: -12, unit: 'count' },
    confidence: 0.94,
    riskTier: 'T1',
    requiresApproval: false,
    status: 'proposed',
    createdAt: '2026-12-02T09:30:00.000Z',
  },
  {
    id: 'rec_125',
    agent: 'paid',
    clientId: 'acme-co',
    title: 'Shift $2,000 from Meta to Google',
    action: 'Move $2,000 monthly budget from Meta Ads to Google Ads',
    rationale: 'Google CPA 22% lower over 30 days.',
    expectedImpact: { metric: 'cpa', delta: -22, unit: 'percent' },
    confidence: 0.61,
    riskTier: 'T3',
    requiresApproval: true,
    status: 'proposed',
    createdAt: '2026-12-02T10:15:00.000Z',
  },
] as const;

export const pulse = {
  revenueMonth: 46500,
  utilizationPct: 74,
  atRiskClients: 1,
  pendingApprovals: 2,
} as const;

export const work = [
  { id: 'work-1', title: 'Q1 landing page refresh', clientId: 'acme-co', status: 'in_progress', dueAt: '2026-12-10T00:00:00.000Z' },
  { id: 'work-2', title: 'Monthly SEO audit', clientId: 'northwind', status: 'todo', dueAt: '2026-12-05T00:00:00.000Z' },
] as const;

```

## `src/mocks/handlers.ts`

```ts
import { http, HttpResponse } from 'msw';
import { clients, engagements, pulse, recommendations, work } from './fixtures';

const BASE = import.meta.env.VITE_GATEWAY_URL ?? 'http://localhost:8787';

export const handlers = [
  http.get(`${BASE}/pulse`, () => HttpResponse.json(pulse)),
  http.get(`${BASE}/clients`, () => HttpResponse.json(clients)),
  http.get(`${BASE}/clients/:id`, ({ params }) => {
    const found = clients.find((c) => c.id === params.id);
    return found ? HttpResponse.json(found) : HttpResponse.json({ error: 'not_found' }, { status: 404 });
  }),
  http.get(`${BASE}/engagements`, () => HttpResponse.json(engagements)),
  http.get(`${BASE}/work`, () => HttpResponse.json(work)),
  http.get(`${BASE}/recommendations`, ({ request }) => {
    const url = new URL(request.url);
    const status = url.searchParams.get('status');
    const riskTier = url.searchParams.get('riskTier');
    const clientId = url.searchParams.get('clientId');
    const list = recommendations.filter(
      (r) =>
        (!status || r.status === status) &&
        (!riskTier || r.riskTier === riskTier) &&
        (!clientId || r.clientId === clientId),
    );
    return HttpResponse.json(list);
  }),
  http.post(`${BASE}/recommendations/:id/approve`, () => HttpResponse.json({ ok: true })),
  http.post(`${BASE}/recommendations/:id/reject`, () => HttpResponse.json({ ok: true })),
  http.get(`${BASE}/telegram/pulse`, () => HttpResponse.json(pulse)),
  http.get(`${BASE}/telegram/approvals`, () =>
    HttpResponse.json(recommendations.filter((r) => r.requiresApproval)),
  ),
];

```

## `src/shared/api/gateway.ts`

```ts
import type { ZodType } from 'zod';

// The only file in the web app that calls fetch. Every hook goes through gatewayRequest.
// Auth, retries, tracing and the MSW swap all live here.

const BASE_URL = import.meta.env.VITE_GATEWAY_URL ?? 'http://localhost:8787';

export class GatewayError extends Error {
  constructor(
    message: string,
    readonly status: number,
    readonly body: unknown,
  ) {
    super(message);
    this.name = 'GatewayError';
  }
}

export interface GatewayRequest<T> {
  method?: 'GET' | 'POST' | 'PATCH';
  path: string;
  body?: unknown;
  schema: ZodType<T>;
  token?: string | null;
  initData?: string;
  retries?: number;
}

function requestId(): string {
  return crypto.randomUUID();
}

export async function gatewayRequest<T>(req: GatewayRequest<T>): Promise<T> {
  const method = req.method ?? 'GET';
  const retries = req.retries ?? (method === 'GET' ? 1 : 0);
  const headers: Record<string, string> = {
    Accept: 'application/json',
    'X-Request-Id': requestId(),
  };
  if (req.body !== undefined) headers['Content-Type'] = 'application/json';
  if (req.token) headers.Authorization = `Bearer ${req.token}`;
  if (req.initData) headers['X-Telegram-Init-Data'] = req.initData;

  let lastError: unknown;
  for (let attempt = 0; attempt <= retries; attempt += 1) {
    try {
      const res = await fetch(`${BASE_URL}${req.path}`, {
        method,
        headers,
        body: req.body === undefined ? undefined : JSON.stringify(req.body),
      });
      const json: unknown = await res.json().catch(() => null);
      if (!res.ok) {
        if (res.status >= 500 && attempt < retries) continue;
        throw new GatewayError(`Gateway ${res.status} on ${req.path}`, res.status, json);
      }
      // Every response is parsed against its contract. Shape drift fails loudly.
      return req.schema.parse(json);
    } catch (err) {
      lastError = err;
      if (err instanceof GatewayError) throw err;
    }
  }
  throw lastError;
}

```

## `src/shared/api/queries.ts`

```ts
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { z } from 'zod';
import {
  Client,
  Engagement,
  ListOf,
  Pulse,
  Recommendation,
  type ApprovalDecision,
} from '../contracts';
import { gatewayRequest } from './gateway';
import { useSession } from '../../app/session';

// TanStack Query hooks. Each one goes through gatewayRequest and is validated by zod.

function useToken(): string | null {
  return useSession((s) => s.token);
}

export function usePulse() {
  const token = useToken();
  return useQuery({
    queryKey: ['pulse'],
    queryFn: () => gatewayRequest({ path: '/pulse', schema: Pulse, token }),
  });
}

export function useClients() {
  const token = useToken();
  return useQuery({
    queryKey: ['clients'],
    queryFn: () => gatewayRequest({ path: '/clients', schema: ListOf(Client), token }),
  });
}

export function useClient(id: string) {
  const token = useToken();
  return useQuery({
    queryKey: ['clients', id],
    queryFn: () => gatewayRequest({ path: `/clients/${id}`, schema: Client, token }),
    enabled: id.length > 0,
  });
}

export function useEngagements() {
  const token = useToken();
  return useQuery({
    queryKey: ['engagements'],
    queryFn: () => gatewayRequest({ path: '/engagements', schema: ListOf(Engagement), token }),
  });
}

export function useRecommendations(params: { status?: string; riskTier?: string } = {}) {
  const token = useToken();
  const qs = new URLSearchParams(
    Object.entries(params).filter((e): e is [string, string] => typeof e[1] === 'string'),
  ).toString();
  return useQuery({
    queryKey: ['recommendations', params],
    queryFn: () =>
      gatewayRequest({
        path: `/recommendations${qs ? `?${qs}` : ''}`,
        schema: ListOf(Recommendation),
        token,
      }),
  });
}

export function useDecide() {
  const token = useToken();
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (decision: ApprovalDecision) => {
      const action = decision.decision === 'approve' ? 'approve' : 'reject';
      return gatewayRequest({
        method: 'POST',
        path: `/recommendations/${decision.recommendationId}/${action}`,
        body: decision,
        schema: z.object({ ok: z.literal(true) }),
        token,
      });
    },
    onSuccess: () => qc.invalidateQueries({ queryKey: ['recommendations'] }),
  });
}

```

## `src/shared/api/telegram.ts`

```ts
import { z } from 'zod';
import { BotAction, ListOf, Pulse, Recommendation } from '../contracts';
import { gatewayRequest } from './gateway';

// /telegram/* endpoints used by the Mini App. Same RBAC as web; initData is validated gateway-side.

export function getTelegramPulse(initData: string) {
  return gatewayRequest({ path: '/telegram/pulse', schema: Pulse, initData });
}

export function getTelegramApprovals(initData: string) {
  return gatewayRequest({ path: '/telegram/approvals', schema: ListOf(Recommendation), initData });
}

export function postTelegramAction(initData: string, action: BotAction) {
  return gatewayRequest({
    method: 'POST',
    path: '/telegram/action',
    body: BotAction.parse(action),
    schema: z.object({ ok: z.literal(true) }),
    initData,
  });
}

```

## `src/shared/contracts/index.ts`

```ts
import { z } from 'zod';

export const Agent = z.enum(['analytics', 'seo', 'content', 'paid', 'lifecycle', 'social', 'ops']);
export type Agent = z.infer<typeof Agent>;

export const RiskTier = z.enum(['T0', 'T1', 'T2', 'T3', 'T4']);
export type RiskTier = z.infer<typeof RiskTier>;

export const Surface = z.enum(['web', 'telegram_bot', 'telegram_mini_app']);
export type Surface = z.infer<typeof Surface>;

export const Client = z.object({
  id: z.string(),
  name: z.string(),
  industry: z.string().optional(),
  status: z.enum(['active', 'paused', 'churned', 'prospect']),
  brandKitId: z.string(),
  healthScore: z.number().min(0).max(100),
  ownerId: z.string(),
  retainer: z.number().optional(),
});
export type Client = z.infer<typeof Client>;

export const Engagement = z.object({
  id: z.string(),
  clientId: z.string(),
  scope: z.string(),
  hoursAllocated: z.number(),
  hoursBurned: z.number(),
  monthlyFee: z.number(),
  start: z.string().datetime(),
  end: z.string().datetime().optional(),
});
export type Engagement = z.infer<typeof Engagement>;

export const Recommendation = z.object({
  id: z.string(),
  agent: Agent,
  clientId: z.string().optional(),
  title: z.string(),
  action: z.string(),
  rationale: z.string(),
  expectedImpact: z.object({
    metric: z.string(),
    delta: z.number(),
    unit: z.string(),
  }),
  cost: z.number().optional(),
  confidence: z.number().min(0).max(1),
  riskTier: RiskTier,
  requiresApproval: z.boolean(),
  status: z.enum(['proposed', 'approved', 'rejected', 'executed', 'failed']),
  createdAt: z.string().datetime(),
});
export type Recommendation = z.infer<typeof Recommendation>;

// Reason is required for reject, optional for approve.
export const ApprovalDecision = z.discriminatedUnion('decision', [
  z.object({
    recommendationId: z.string(),
    decision: z.literal('approve'),
    reason: z.string().min(3).optional(),
    actorId: z.string(),
    surface: Surface,
  }),
  z.object({
    recommendationId: z.string(),
    decision: z.literal('reject'),
    reason: z.string().min(3),
    actorId: z.string(),
    surface: Surface,
  }),
]);
export type ApprovalDecision = z.infer<typeof ApprovalDecision>;

export const LinkedSession = z.object({
  id: z.string(),
  userId: z.string(),
  telegramId: z.string(),
  telegramUsername: z.string().optional(),
  linkedAt: z.string().datetime(),
  lastSeenAt: z.string().datetime(),
});
export type LinkedSession = z.infer<typeof LinkedSession>;

export const NotificationType = z.enum([
  'anomaly',
  'approval_t1',
  'approval_t2',
  'approval_t3',
  'mention',
  'deadline',
  'invoice_paid',
  'client_at_risk',
  'kill_switch',
  'weekly_digest',
]);
export type NotificationType = z.infer<typeof NotificationType>;

export const NotificationPref = z.object({
  userId: z.string(),
  type: NotificationType,
  channel: z.enum(['web', 'telegram', 'both', 'none']),
  loudness: z.enum(['silent', 'normal', 'loud']),
});
export type NotificationPref = z.infer<typeof NotificationPref>;

export const BotAction = z.discriminatedUnion('kind', [
  z.object({
    kind: z.literal('approve'),
    recommendationId: z.string(),
    reason: z.string().optional(),
  }),
  z.object({
    kind: z.literal('reject'),
    recommendationId: z.string(),
    reason: z.string().min(3),
  }),
  z.object({
    kind: z.literal('snooze'),
    type: z.string(),
    until: z.string().datetime(),
  }),
  z.object({
    kind: z.literal('log_time'),
    clientId: z.string(),
    hours: z.number().positive(),
    activity: z.string(),
  }),
]);
export type BotAction = z.infer<typeof BotAction>;

export const Pulse = z.object({
  revenueMonth: z.number(),
  utilizationPct: z.number().min(0).max(100),
  atRiskClients: z.number().int().nonnegative(),
  pendingApprovals: z.number().int().nonnegative(),
});
export type Pulse = z.infer<typeof Pulse>;

export const ListOf = <T extends z.ZodTypeAny>(item: T) => z.array(item);

export const Work = z.object({
  id: z.string(),
  title: z.string(),
  clientId: z.string(),
  status: z.enum(['todo', 'in_progress', 'review', 'done']),
  dueAt: z.string().datetime(),
});
export type Work = z.infer<typeof Work>;

```

## `src/shared/notifications/templates.ts`

```ts
import type { NotificationType } from '../contracts';

// One spec per notification type. Three renderers (web toast, Telegram message,
// Mini App card) read the same spec, so the wording cannot drift between channels.

export type Loudness = 'silent' | 'normal' | 'loud';

export interface NotificationSpec {
  type: NotificationType;
  title: string;
  bodyLines: [string?, string?, string?];
  fields: { label: string; value: string }[];
  actions: ('approve' | 'reject' | 'details' | 'snooze')[];
  deepLink: string;
  loudness: Loudness;
}

export interface TemplateInput {
  title: string;
  lines: string[];
  fields?: { label: string; value: string }[];
  recommendationId?: string;
}

const CONFIG: Record<
  NotificationType,
  { loudness: Loudness; actions: NotificationSpec['actions']; path: (id?: string) => string }
> = {
  anomaly: { loudness: 'silent', actions: ['details'], path: () => '/audit' },
  approval_t1: { loudness: 'normal', actions: ['approve', 'reject', 'details'], path: (id) => `/recommendations/${id ?? ''}` },
  approval_t2: { loudness: 'normal', actions: ['approve', 'reject', 'details', 'snooze'], path: (id) => `/recommendations/${id ?? ''}` },
  approval_t3: { loudness: 'loud', actions: ['approve', 'reject', 'details'], path: (id) => `/approvals?focus=${id ?? ''}` },
  mention: { loudness: 'normal', actions: ['details'], path: () => '/' },
  deadline: { loudness: 'normal', actions: ['details', 'snooze'], path: () => '/work' },
  invoice_paid: { loudness: 'silent', actions: ['details'], path: () => '/billing' },
  client_at_risk: { loudness: 'loud', actions: ['details'], path: () => '/clients' },
  kill_switch: { loudness: 'loud', actions: ['details'], path: () => '/guardrails' },
  weekly_digest: { loudness: 'silent', actions: ['details'], path: () => '/' },
};

export function buildSpec(type: NotificationType, input: TemplateInput): NotificationSpec {
  const cfg = CONFIG[type];
  const [a, b, c] = input.lines.slice(0, 3);
  return {
    type,
    title: input.title,
    bodyLines: [a, b, c],
    fields: input.fields ?? [],
    actions: cfg.actions,
    deepLink: `https://bikomarkets.com${cfg.path(input.recommendationId)}?surface=tg`,
    loudness: cfg.loudness,
  };
}

// Renderer 1: web toast
export function renderWebToast(spec: NotificationSpec): { title: string; body: string } {
  return {
    title: spec.title,
    body: spec.bodyLines.filter(Boolean).join(' · '),
  };
}

// Renderer 2: Telegram message (plain text; the bot attaches inline keyboards from `actions`)
export function renderTelegramText(spec: NotificationSpec): string {
  const lines = [spec.title, ...spec.bodyLines.filter((l): l is string => Boolean(l))];
  for (const f of spec.fields) lines.push(`${f.label}: ${f.value}`);
  return lines.join('\n');
}

// Renderer 3: Mini App card
export function renderMiniAppCard(spec: NotificationSpec): {
  heading: string;
  lines: string[];
  fields: { label: string; value: string }[];
  actions: NotificationSpec['actions'];
  openOnWeb: string;
} {
  return {
    heading: spec.title,
    lines: spec.bodyLines.filter((l): l is string => Boolean(l)),
    fields: spec.fields,
    actions: spec.actions,
    openOnWeb: spec.deepLink,
  };
}

```

## `tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2023", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noEmit": true,
    "isolatedModules": true,
    "skipLibCheck": true,
    "types": ["vite/client"]
  },
  "include": ["src"]
}

```

## `vite.config.ts`

```ts
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: { port: 5173 },
});

```

