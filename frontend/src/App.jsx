import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Login from './pages/public/Login';
import PatientDashboard from './pages/patient/PatientDashboard';
import ProviderDashboard from './pages/provider/ProviderDashboard';
import Profile from './pages/patient/Profile';
import RoleRoute from './components/common/RoleRoute';

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/login" element={<Login />} />
          
          {/* Patient Routes */}
          <Route 
            path="/patient/dashboard" 
            element={
              <RoleRoute allowedRoles={['patient']}>
                <PatientDashboard />
              </RoleRoute>
            } 
          />
          <Route 
            path="/patient/profile" 
            element={
              <RoleRoute allowedRoles={['patient']}>
                <Profile />
              </RoleRoute>
            } 
          />

          {/* Provider Routes */}
          <Route 
            path="/provider/dashboard" 
            element={
              <RoleRoute allowedRoles={['provider']}>
                <ProviderDashboard />
              </RoleRoute>
            } 
          />

          <Route path="/" element={<Navigate to="/login" />} />
          <Route path="/unauthorized" element={<h1>403 - Unauthorized</h1>} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;