import React, { useEffect, useState } from 'react';
import axios from 'axios';

const ServerList = () => {
  const [servers, setServers] = useState([]);

  useEffect(() => {
    axios.get('/api/server/1')
      .then(response => setServers([response.data]))
      .catch(error => console.error(error));
  }, []);

  return (
    <div>
      <h2>Server List</h2>
      <ul>
        {servers.map(server => (
          <li key={server.id}>
            {server.ip_address} - CPU: {server.cpu_usage}% - Memory: {server.memory_usage}%
          </li>
        ))}
      </ul>
    </div>
  );
};

export default ServerList;
