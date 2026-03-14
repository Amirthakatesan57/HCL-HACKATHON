import { useEffect, useState } from 'react';
import api from '../../api/axios';

export default function Profile() {
  const [formData, setFormData] = useState({
    full_name: '',
    allergies: '',
    medications: '',
    phone: ''
  });

  useEffect(() => {
    const fetchProfile = async () => {
      const res = await api.get('/profile/me');
      setFormData(res.data);
    };
    fetchProfile();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    await api.put('/profile/me', formData);
    alert('Profile Updated');
  };

  return (
    <div style={{ padding: '2rem', maxWidth: '600px', margin: '0 auto' }}>
      <h2>My Health Profile</h2>
      <form onSubmit={handleSubmit}>
        {Object.keys(formData).map(key => (
          <div key={key} style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', marginBottom: '0.5rem', textTransform: 'capitalize' }}>
              {key.replace('_', ' ')}
            </label>
            <input
              type="text"
              value={formData[key] || ''}
              onChange={(e) => setFormData({ ...formData, [key]: e.target.value })}
              style={{ width: '100%', padding: '0.5rem' }}
            />
          </div>
        ))}
        <button type="submit" style={{ padding: '0.5rem 2rem', background: '#28a745', color: '#fff' }}>
          Save Changes
        </button>
      </form>
    </div>
  );
}