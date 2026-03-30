# Constitution — Region Directory (EO / NAO / AO)

## Non‑Negotiables
- Code must be generated using GitHub Copilot from these specs and constitution.
- No manual code edits; changes must be made by updating specs and regenerating.

## Product Scope (Brownfield)
- This is a brownfield internal tool: existing project teams already have regions and managers.
- Regions are fixed: EO, NAO, AO.

## Security & Access
- The application must require login before any data is visible.
- Post‑login, the site is visible to all authenticated team members.

## Data Rules
- Each person has:
  - EmployeeId (required, unique)
  - DisplayName (required)
  - Region (required: EO | NAO | AO)
  - ManagerId (required)
  - Team (required)
- A person can create/update their own record.
- Any authenticated user can search and view records.

## UX Requirements
- Modern UI (cards, buttons, styled like an enterprise dashboard).
- Dashboard includes a top search bar.
- Regions shown as EO/NAO/AO cards, each with Add and View actions.

## Quality
- Clear validation messages for required fields.
- Simple navigation (Login → Dashboard → Add/View/Search).