import React from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import '../styles/SearchResults.css';

interface Person {
  id: number;
  employee_id: string;
  display_name: string;
  region: string;
  manager_id: string;
  team: string;
}

const SearchResults: React.FC = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const query = location.state?.query || '';
  const results = location.state?.results || [];

  if (!query && results.length === 0) {
    navigate('/dashboard');
    return null;
  }

  return (
    <div className="search-results-container">
      <div className="results-header">
        <button className="back-button" onClick={() => navigate('/dashboard')}>
          ← Back to Dashboard
        </button>
        <h1>Search Results</h1>
        <p>Results for: <strong>{query}</strong></p>
      </div>

      {results.length === 0 && (
        <div className="no-results">No results found for "{query}"</div>
      )}

      {results.length > 0 && (
        <div className="results-table-container">
          <table className="results-table">
            <thead>
              <tr>
                <th>Employee ID</th>
                <th>Display Name</th>
                <th>Region</th>
                <th>Manager ID</th>
                <th>Team</th>
              </tr>
            </thead>
            <tbody>
              {results.map((person: Person) => (
                <tr key={person.id}>
                  <td>{person.employee_id}</td>
                  <td>{person.display_name}</td>
                  <td>{person.region}</td>
                  <td>{person.manager_id}</td>
                  <td>{person.team}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default SearchResults;
