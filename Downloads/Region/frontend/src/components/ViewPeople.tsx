import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getPersonsByRegion } from '../services/api';
import '../styles/ViewPeople.css';

interface Person {
  id: number;
  employee_id: string;
  display_name: string;
  region: string;
  manager_id: string;
  team: string;
}

const ViewPeople: React.FC = () => {
  const { region } = useParams<{ region: string }>();
  const navigate = useNavigate();
  const [persons, setPersons] = useState<Person[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const loadPersons = async () => {
      if (!region) return;

      setLoading(true);
      setError('');
      try {
        const data = await getPersonsByRegion(region);
        setPersons(data);
      } catch (err: any) {
        const errorMessage = err.response?.data?.error || 'Failed to load persons';
        setError(errorMessage);
      }
      setLoading(false);
    };

    loadPersons();
  }, [region]);

  return (
    <div className="view-people-container">
      <div className="view-people-header">
        <button className="back-button" onClick={() => navigate('/dashboard')}>
          ← Back to Dashboard
        </button>
        <h1>People in {region} Region</h1>
      </div>

      {loading && <div className="loading">Loading...</div>}
      {error && <div className="error-message">{error}</div>}
      {!loading && persons.length === 0 && (
        <div className="no-results">No people found in {region} region</div>
      )}

      {!loading && persons.length > 0 && (
        <div className="people-table-container">
          <table className="people-table">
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
              {persons.map((person) => (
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

export default ViewPeople;
