"""Main application component.

Fetches server data from the FastAPI backend and renders a table.
"""

import React, { useEffect, useState } from "react";
import axios from "axios";
import ServerTable from "./components/ServerTable";

interface Server {
  id: number;
  hostname: string;
  ip_address: string;
  location: string;
  model: string;
  serial_number: string;
  status: string;
  cpu_usage?: number;
  memory_usage?: number;
  temperature?: number;
  power_consumption?: number;
}

const App: React.FC = () => {
  const [servers, setServers] = useState<Server[]>([]);

  useEffect(() => {
    const fetchServers = async () => {
      try {
        const res = await axios.get("/api/servers/");
        setServers(res.data);
      } catch (err) {
        console.error("Failed to fetch servers", err);
      }
    };
    fetchServers();
  }, []);

  return (
    <div className="container">
      <h1>Data Center Management</h1>
      <ServerTable servers={servers} />
    </div>
  );
};

export default App;
