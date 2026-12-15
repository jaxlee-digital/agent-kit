# Code: Ruby and Rails

- **The Rails way** unless there's a concrete reason to deviate. Prefer Rails built-ins over gems.
- **Lint:** `bundle exec rubocop <changed files>` with the project's config. New projects: `standard` or RuboCop + rubocop-rails.
- **Tests:** the project's framework. Personal default: RSpec + factory_bot. Also common: Minitest + shoulda-context + Mocha + FactoryBot. Real database, not mocks.
- **Jobs:** Sidekiq + Redis for anything user-facing that can take over 200 ms.

## Where code goes
- **Controllers stay thin.** No business logic.
- **Domain operations on records:** service objects (for example `Services::*` under models).
- **External integrations** (APIs, AI, oEmbed, GitHub): a separate services layer, apart from domain services.
- **All writes for a resource go through one service,** never straight from controllers or models.
- **Presenters** decorate for views only. Never called from models.
- **Authorization:** one policy class per resource. Each verb pairs a SQL scope with a Ruby instance check, and parity tests keep them in agreement. Call policies directly from controllers: `Policy.editable_scope(user).find_by(...)`. Replaces CanCan-style `load_and_authorize_resource` as files are touched.
- **Middleware** runs on every request: treat as sensitive.

## Safety
- Strong parameters. No raw SQL interpolation.
- Escape user input before any shell call (`Shellwords.escape`).
- Migrations: reversible, safe on a live database, no data backfills inside schema migrations. Agents generate them; humans run them.
- Watch for N+1 (`includes`, `strict_loading` in development).
- Secrets in Rails credentials or env. Agents never read or edit the encrypted credentials.

## Front end in Rails
Turbo for navigation and forms, Stimulus for interactive components, plain ES6+ (see `javascript.md`). No jQuery in new code.
