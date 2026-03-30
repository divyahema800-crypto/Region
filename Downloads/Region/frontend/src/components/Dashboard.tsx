import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { searchPersons } from '../services/api';
import { useAuth } from '../hooks/useAuth';
import '../styles/Dashboard.css';

interface SearchResult {
  id: number;
  employee_id: string;
  display_name: string;
}

const Dashboard: React.FC = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState<SearchResult[]>([]);
  const [showDropdown, setShowDropdown] = useState(false);
  const [loading, setLoading] = useState(false);
  const { logout, email } = useAuth();
  const navigate = useNavigate();

  const handleSearch = async (query: string) => {
    setSearchQuery(query);
    
    if (!query.trim()) {
      setSearchResults([]);
      setShowDropdown(false);
      return;
    }

    setLoading(true);
    try {
      const results = await searchPersons(query);
      setSearchResults(results);
      setShowDropdown(true);
    } catch (error) {
      console.error('Search error:', error);
      setSearchResults([]);
    }
    setLoading(false);
  };

  const handleSelectResult = (result: SearchResult) => {
    navigate('/search-results', { state: { query: searchQuery, results: [result] } });
    setSearchQuery('');
    setShowDropdown(false);
  };

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const handleAddClick = (region: string) => {
    navigate('/add-person', { state: { region } });
  };

  const handleViewClick = (region: string) => {
    navigate(`/view-people/${region}`);
  };

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <div className="header-left">
          <h1>Region Directory</h1>
        </div>
        <div className="search-bar-container">
          <input
            type="text"
            placeholder="Search by Employee ID or Name"
            value={searchQuery}
            onChange={(e) => handleSearch(e.target.value)}
            onFocus={() => searchQuery && setShowDropdown(true)}
            className="search-bar"
          />
          {showDropdown && (
            <div className="search-dropdown">
              {loading && <div className="dropdown-item">Searching...</div>}
              {!loading && searchResults.length === 0 && searchQuery && (
                <div className="dropdown-item">No results found</div>
              )}
              {!loading && searchResults.map((result) => (
                <div
                  key={result.id}
                  className="dropdown-item"
                  onClick={() => handleSelectResult(result)}
                >
                  <strong>{result.employee_id}</strong> - {result.display_name}
                </div>
              ))}
            </div>
          )}
        </div>
        <div className="header-right">
          <span className="user-email">{email}</span>
          <button onClick={handleLogout} className="logout-button">
            Logout
          </button>
        </div>
      </div>

      <div className="dashboard-content">
        <div className="region-cards-container">
          {['EO', 'NAO', 'AO'].map((region) => (
            <div key={region} className="region-card">
              <h2>{region}</h2>
              <p>Manage {region} region members</p>
              <div className="card-buttons">
                <button
                  className="add-button"
                  onClick={() => handleAddClick(region)}
                >
                  Add
                </button>
                <button
                  className="view-button"
                  onClick={() => handleViewClick(region)}
                >
                  View
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
