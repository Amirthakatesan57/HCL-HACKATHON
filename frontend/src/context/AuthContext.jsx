import { createContext, useState, useContext, useEffect } from 'react';
import api from '../api/axios';
import { jwtDecode } from "jwt-decode";

const AuthContext = createContext({});

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);

  const logout = () => {
    localStorage.removeItem('token');
    setUser(null);
  };

  const login = async (email, password) => {
    // Note: If your FastAPI backend uses OAuth2PasswordRequestForm, 
    // you might need to send this as FormData instead of JSON.
    const res = await api.post('/auth/login', { email, password });
    
    localStorage.setItem('token', res.data.access_token);
    const decoded = jwtDecode(res.data.access_token);
    
    setUser({ email: decoded.sub, role: decoded.role });
    return res.data;
  };

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (token) {
      try {
        const decoded = jwtDecode(token);
        
        // Check if token is expired
        if (decoded.exp * 1000 < Date.now()) {
          logout();
        } else {
          setUser({ email: decoded.sub, role: decoded.role });
        }
      } catch (e) {
        console.error("Invalid token:", e);
        logout(); // Safely clear bad tokens
      }
    }
  }, []);

  return (
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);