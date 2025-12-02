import React, { useState } from 'react';
import UserForm from './components/UserForm.jsx';
import UserList from './components/UserList.jsx';
import './App.css';

function App() {
  const [refresh, setRefresh] = useState(false);

  const handleUserAdded = () => {
    setRefresh(r => !r);
  };

  return (
    <div className="container">
      <h1>Sample Project</h1>
      <UserForm onUserAdded={handleUserAdded} />
      <UserList refresh={refresh} />
    </div>
  );
}

export default App;
