"""Table component for displaying server information.
"""

import React from "react";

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

interface Props {
  servers: Server[];
}

const ServerTable: React.FC<Props> = ({ servers }) => {
  return (
    <<table className="table table-striped">
      <thead>
        <tr>
          <th>ID</th>
          <th>Hostname</th>
          <th>IP</th>
          <th>Location</th>
          <th>Model</th>
          <th>Status</th>
          <th>CPU %</th>
          <th>Memory %</th>
          <th>Temp °C</th>
          <th>Power kW</th>
        </tr>
      </thead>
      <tbody>
        {servers.map((s) => (
          <tr key={s.id}>
            <td>{s.id}</td>
            <td>{s.hostname}</td>
            <td>{s.ip_address}</td>
            <td>{s.location}</td>
            <td>{s.model}</td>
            <td>{s.status}</td>
            <td>{s.cpu_usage ?? "-"}</td>
            <td>{s.memory_usage ?? "-"}</td>
            <td>{s.temperature ?? "-"}</td>
            <td>{s.power_consumption ?? "-"}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
};

export default ServerTable;
