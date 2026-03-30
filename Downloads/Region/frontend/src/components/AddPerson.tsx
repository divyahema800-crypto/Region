import React, { useState } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { addPerson } from '../services/api';
import '../styles/AddPerson.css';

interface PersonData {
  employee_id: string;
  display_name: string;
  region: string;
  manager_id: string;
  team: string;
}

const AddPerson: React.FC = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const preselectedRegion = location.state?.region;

  const [formData, setFormData] = useState<PersonData>({
    employee_id: '',
    display_name: '',
    region: preselectedRegion || 'EO',
    manager_id: '',
    team: '',
  });

  const [errors, setErrors] = useState<Record<string, string>>({});
  const [loading, setLoading] = useState(false);
  const [successMessage, setSuccessMessage] = useState('');

  const validateForm = (): boolean => {
    const newErrors: Record<string, string> = {};

    if (!formData.employee_id.trim())
      newErrors.employee_id = 'Employee ID is required';
    if (!formData.display_name.trim())
      newErrors.display_name = 'Display Name is required';
    if (!formData.region) newErrors.region = 'Region is required';
    if (!formData.manager_id.trim())
      newErrors.manager_id = 'Manager ID is required';
    if (!formData.team.trim()) newErrors.team = 'Team is required';

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
    // Clear error for this field when user starts typing
    if (errors[name]) {
      setErrors((prev) => ({
        ...prev,
        [name]: '',
      }));
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!validateForm()) return;

    setLoading(true);
    try {
      const response = await addPerson(formData);
      console.log('[AddPerson] Success:', response);
      setSuccessMessage('Person added successfully!');
      setTimeout(() => {
        navigate('/dashboard');
      }, 2000);
    } catch (error: any) {
      console.error('[AddPerson] Error:', error);
      const errorMessage = error.response?.data?.error || error.message || 'Failed to add person';
      console.error('[AddPerson] Error Message:', errorMessage);
      setErrors({ submit: errorMessage });
    }
    setLoading(false);
  };

  return (
    <div className="add-person-container">
      <div className="add-person-card">
        <h1>Add New Person</h1>
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Employee ID *</label>
            <input
              type="text"
              name="employee_id"
              value={formData.employee_id}
              onChange={handleChange}
              placeholder="EMP001"
              disabled={loading}
            />
            {errors.employee_id && (
              <p className="error-text">{errors.employee_id}</p>
            )}
          </div>

          <div className="form-group">
            <label>Display Name *</label>
            <input
              type="text"
              name="display_name"
              value={formData.display_name}
              onChange={handleChange}
              placeholder="John Doe"
              disabled={loading}
            />
            {errors.display_name && (
              <p className="error-text">{errors.display_name}</p>
            )}
          </div>

          <div className="form-group">
            <label>Region *</label>
            <select
              name="region"
              value={formData.region}
              onChange={handleChange}
              disabled={loading}
            >
              <option value="EO">EO</option>
              <option value="NAO">NAO</option>
              <option value="AO">AO</option>
            </select>
            {errors.region && <p className="error-text">{errors.region}</p>}
          </div>

          <div className="form-group">
            <label>Manager ID *</label>
            <input
              type="text"
              name="manager_id"
              value={formData.manager_id}
              onChange={handleChange}
              placeholder="MGR001"
              disabled={loading}
            />
            {errors.manager_id && (
              <p className="error-text">{errors.manager_id}</p>
            )}
          </div>

          <div className="form-group">
            <label>Team *</label>
            <input
              type="text"
              name="team"
              value={formData.team}
              onChange={handleChange}
              placeholder="Backend Team"
              disabled={loading}
            />
            {errors.team && <p className="error-text">{errors.team}</p>}
          </div>

          {errors.submit && <div className="error-message">{errors.submit}</div>}
          {successMessage && (
            <div className="success-message">{successMessage}</div>
          )}

          <div className="form-buttons">
            <button
              type="submit"
              disabled={loading}
              className="save-button"
            >
              {loading ? 'Saving...' : 'Save'}
            </button>
            <button
              type="button"
              onClick={() => navigate('/dashboard')}
              disabled={loading}
              className="cancel-button"
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default AddPerson;
