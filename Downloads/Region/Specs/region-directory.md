# Region Directory Website (EO / NAO / AO)

## Problem
In a large team, asking each member which region they belong to is slow and inconsistent.
We need a self-service directory where each person registers their region and manager details.
Everyone should be able to search and view the mapping.

## Users
- Member (self-register/update own details)
- Viewer (search and view people and their region/manager)

## Core Capabilities
1) Login required.
2) Dashboard after login:
   - Region cards: EO, NAO, AO
   - Each card provides:
     - Add button
     - View button
   - A global search bar at top
3) Add person:
   - EmployeeId
   - DisplayName
   - Region (EO/NAO/AO)
   - ManagerId
   - Team
   - Save/Update
4) Search:
   - Search by EmployeeId or DisplayName
   - Search results show: EmployeeId, DisplayName, Region, ManagerId, Team
5) View by region:
   - List people belonging to a selected region

## Non-Functional Requirements
- Simple, modern UI (cards/buttons)
- Fast search experience
- Works in Visual Studio with Copilot-generated implementation