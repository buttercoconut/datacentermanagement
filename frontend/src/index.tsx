"""Frontend entry point.

A minimal React application that displays a list of servers and
their health status.  The UI is intentionally simple – the focus
is on demonstrating the integration with the backend API.
"""

import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(<React.StrictMode><App /></React.StrictMode>);
