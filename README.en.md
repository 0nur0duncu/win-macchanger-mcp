# Windows MAC Changer MCP Server

Languages: [English](README.en.md) | [Türkçe](README.tr.md) | [Deutsch](README.de.md)

### English

This is a FastMCP server that provides tools to manage MAC addresses on Windows, designed for use with AI assistants like Claude. It acts as a Windows-equivalent of the popular Linux `macchanger` utility.

The server wraps native Windows PowerShell commands to provide the following functionality:

- **List network interfaces**: Discover available network adapters.
- **Show MAC address**: View the current MAC address of an interface.
- **Set a random MAC**: Assign a new, randomly generated MAC address.
- **Set a specific MAC**: Assign a specific MAC address you provide.
- **Reset MAC**: Restore the original, factory-set hardware MAC address.

#### 🚨 IMPORTANT: Administrator Privileges Required 🚨

To change a MAC address, this script **must be run with Administrator privileges**.

When you use this server with an AI assistant like Claude Desktop, you must run the client application (e.g., `Claude.exe`) as an Administrator for the tools to work correctly.

- **To run as Administrator**: Right-click the application's icon and select "Run as administrator".

Operations that only read information (like `show_mac` or `list_interfaces`) do not require special privileges.

#### Setup & Usage

1.  **Save the Code**: Save the provided `windows_macchanger_mcp.py` file to your computer.
2.  **Install FastMCP**: If you haven't already, install the `fastmcp` library.
    ```bash
    pip install fastmcp
    ```
3.  **Install the Server in Claude**: Use the `fastmcp` command-line tool to install the server for Claude Desktop. Open a terminal (preferably as an Administrator) and run:
    ```bash
    fastmcp install claude-desktop path\to\your\windows_macchanger_mcp.py
    ```
4.  **Restart Claude**: Completely close and restart the Claude Desktop application (ensure you run it as an Administrator if you plan to change MAC addresses).

You can now use the tools in Claude by asking it to perform tasks like "list my network interfaces" or "set a random mac address for my Wi-Fi adapter".


