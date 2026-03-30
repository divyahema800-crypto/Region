# Acceptance Criteria

## Login
- Given a user is not authenticated, when they open the base URL, they see Login.
- Given a user is authenticated, when they open the base URL, they see Dashboard.

## Add Person
- Required fields: EmployeeId, Name, Region, ManagerId, Team.
- EmployeeId must be unique.
- A user can update their own record if it already exists.

## Search
- Search supports EmployeeId exact match and Name partial match.
- Search results show EmployeeId, Name, Region, ManagerId, Team.

## View by Region
- Selecting EO shows only EO people.
- Selecting NAO shows only NAO people.
- Selecting AO shows only AO people.

## UI
- Dashboard displays 3 region cards with Add and View buttons.
- Site uses modern UI styling (cards/buttons).