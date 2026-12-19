"""Educational Network Security Awareness Simulator.

SAFETY NOTICE:
- Strictly fictional RFC 5737 / private documentation network topology.
- Zero real socket connections, zero ping/nmap/network scanning.
"""

FICTIONAL_DEVICES = [
    {
        "id": "dev-gateway",
        "name": "Campus Edge Firewall / Router",
        "ip": "192.0.2.1",
        "role": "Gateway",
        "os_label": "Hardened Router OS (Fictional)",
        "risk_level": "Low",
        "summary": "Primary perimeter device filtering inbound and outbound packets between the fictional LAN and the internet.",
        "ports": [
            {"port": 22, "protocol": "TCP", "service": "SSH", "state": "filtered", "risk": "Low", "note": "Restricted to internal admin VPN only."},
            {"port": 23, "protocol": "TCP", "service": "Telnet", "state": "closed", "risk": "Safe", "note": "Disabled because Telnet sends credentials in cleartext."},
            {"port": 53, "protocol": "UDP", "service": "DNS", "state": "open", "risk": "Low", "note": "Handles domain name resolution for local subnet."},
            {"port": 80, "protocol": "TCP", "service": "HTTP", "state": "closed", "risk": "Low", "note": "Plain HTTP management interface disabled."},
            {"port": 443, "protocol": "TCP", "service": "HTTPS", "state": "open", "risk": "Low", "note": "Encrypted TLS admin portal with MFA."},
        ],
    },
    {
        "id": "dev-web",
        "name": "Training Web Server",
        "ip": "192.0.2.10",
        "role": "Web Server",
        "os_label": "Linux Server LTS (Fictional)",
        "risk_level": "Medium",
        "summary": "Hosts the fictional campus awareness website. Port 80 should redirect to HTTPS (443).",
        "ports": [
            {"port": 22, "protocol": "TCP", "service": "SSH", "state": "open", "risk": "Medium", "note": "Should use key-based auth and IP allow-lists rather than passwords."},
            {"port": 80, "protocol": "TCP", "service": "HTTP", "state": "open", "risk": "Medium", "note": "Unencrypted traffic — configure automatic 301 redirect to port 443."},
            {"port": 443, "protocol": "TCP", "service": "HTTPS", "state": "open", "risk": "Low", "note": "Encrypted TLS 1.3 web service."},
            {"port": 3306, "protocol": "TCP", "service": "MySQL", "state": "filtered", "risk": "Low", "note": "Firewall properly blocks direct external access to database."},
            {"port": 8080, "protocol": "TCP", "service": "HTTP-Alt", "state": "closed", "risk": "Safe", "note": "No staging app running publicly."},
        ],
    },
    {
        "id": "dev-db",
        "name": "Demo Records Database",
        "ip": "192.0.2.25",
        "role": "Database",
        "os_label": "Database Appliance (Fictional)",
        "risk_level": "High",
        "summary": "Misconfigured fictional server exposing legacy remote services alongside its database port!",
        "ports": [
            {"port": 21, "protocol": "TCP", "service": "FTP", "state": "open", "risk": "High", "note": "Insecure cleartext file transfer — replace with SFTP (port 22)."},
            {"port": 22, "protocol": "TCP", "service": "SSH", "state": "open", "risk": "Medium", "note": "Limit SSH strictly to internal jump hosts."},
            {"port": 23, "protocol": "TCP", "service": "Telnet", "state": "open", "risk": "Critical", "note": "CRITICAL RISK: Unencrypted remote login exposes passwords on the wire."},
            {"port": 3306, "protocol": "TCP", "service": "MySQL", "state": "open", "risk": "High", "note": "Database port should NEVER be exposed directly to general user subnets."},
            {"port": 5432, "protocol": "TCP", "service": "PostgreSQL", "state": "closed", "risk": "Safe", "note": "Service not installed on this node."},
        ],
    },
    {
        "id": "dev-workstation",
        "name": "Student Lab Workstation",
        "ip": "192.0.2.42",
        "role": "Workstation",
        "os_label": "Desktop OS (Fictional)",
        "risk_level": "Low",
        "summary": "Ordinary student laptop with host firewall active, blocking most unsolicited inbound probes.",
        "ports": [
            {"port": 22, "protocol": "TCP", "service": "SSH", "state": "closed", "risk": "Safe", "note": "Remote shell service turned off."},
            {"port": 135, "protocol": "TCP", "service": "RPC", "state": "filtered", "risk": "Low", "note": "Blocked by Windows/host firewall."},
            {"port": 445, "protocol": "TCP", "service": "SMB", "state": "filtered", "risk": "Low", "note": "File sharing restricted to prevent lateral worm spread."},
            {"port": 3389, "protocol": "TCP", "service": "RDP", "state": "closed", "risk": "Safe", "note": "Remote Desktop disabled for safety."},
            {"port": 5353, "protocol": "UDP", "service": "mDNS", "state": "open", "risk": "Low", "note": "Local network printer/device discovery only."},
        ],
    },
    {
        "id": "dev-iot",
        "name": "Smart Lobby Camera (IoT)",
        "ip": "192.0.2.88",
        "role": "IoT Device",
        "os_label": "Embedded Firmware (Fictional)",
        "risk_level": "High",
        "summary": "Example of why IoT gadgets should live on an isolated VLAN — legacy services are frequently left enabled.",
        "ports": [
            {"port": 23, "protocol": "TCP", "service": "Telnet", "state": "open", "risk": "Critical", "note": "Default IoT Telnet interfaces are prime targets for automated botnets."},
            {"port": 80, "protocol": "TCP", "service": "HTTP", "state": "open", "risk": "High", "note": "Unencrypted web admin login page."},
            {"port": 443, "protocol": "TCP", "service": "HTTPS", "state": "closed", "risk": "Medium", "note": "TLS not configured on older camera firmware."},
            {"port": 554, "protocol": "TCP", "service": "RTSP", "state": "open", "risk": "Medium", "note": "Video streaming port — must stay isolated from the public internet."},
            {"port": 1900, "protocol": "UDP", "service": "UPnP", "state": "open", "risk": "High", "note": "Disable UPnP so IoT devices cannot silently open router ports."},
        ],
    },
]

NETWORK_CONCEPTS = [
    {
        "title": "IP Addresses (IPv4 & IPv6)",
        "summary": "Unique logical labels that identify devices on a network so packets know where to originate and arrive.",
        "points": [
            "Public IPs are globally routable; private IPs (e.g., 192.168.x.x, 10.x.x.x) serve internal LANs.",
            "This lab uses RFC 5737 documentation addresses (192.0.2.x) reserved strictly for teaching examples.",
        ],
    },
    {
        "title": "Ports & Protocols",
        "summary": "If an IP address is a building, a port number (0–65535) is the apartment door routing traffic to a specific service.",
        "points": [
            "Well-known ports (0–1023) include SSH (22), DNS (53), HTTP (80), and HTTPS (443).",
            "Unused open ports unnecessarily enlarge the system's attack surface.",
        ],
    },
    {
        "title": "TCP vs UDP",
        "summary": "Two foundational transport protocols balancing reliability versus speed.",
        "points": [
            "TCP (Transmission Control Protocol) uses a 3-way handshake (SYN → SYN-ACK → ACK) for reliable ordered delivery.",
            "UDP (User Datagram Protocol) is connectionless and faster — ideal for DNS lookups, VoIP calls, and live video.",
        ],
    },
    {
        "title": "Firewalls & Segmentation",
        "summary": "Traffic checkpoints enforcing allow/deny rules across IP addresses, ports, and protocols.",
        "points": [
            "Default-deny policies block unsolicited inbound traffic unless explicitly allowed.",
            "Network segmentation isolates IoT devices and databases from everyday user laptops.",
        ],
    },
]


def simulate_device_scan(device_id: str, firewall_hardened: bool = False) -> dict:
    """Return simulated port scan results for a fictional subnet device."""
    device = next((d for d in FICTIONAL_DEVICES if d["id"] == device_id), None)
    if not device:
        raise ValueError("Selected fictional device not found.")

    ports_result = []
    open_count = 0
    risky_count = 0
    for p in device["ports"]:
        state = p["state"]
        risk = p["risk"]
        note = p["note"]
        if firewall_hardened and p["port"] in {21, 23, 80, 3306, 1900, 554} and state == "open":
            state = "filtered"
            risk = "Low"
            note = f"Mitigated by simulated firewall policy: inbound {p['service']} ({p['port']}) blocked."
        if state == "open":
            open_count += 1
        if risk in {"High", "Critical"} and state == "open":
            risky_count += 1
        ports_result.append({**p, "state": state, "risk": risk, "note": note})

    if risky_count > 0:
        recommendation = (
            f"Found {risky_count} high-risk open port(s) on this fictional device. Toggle the Simulated Firewall Policy "
            f"to see how blocking insecure legacy ports (Telnet, FTP, exposed DBs, UPnP) reduces risk immediately."
        )
    elif firewall_hardened:
        recommendation = "Simulated firewall rules blocked risky inbound ports! Always pair firewalls with patching and encryption."
    else:
        recommendation = "This fictional device maintains a relatively small exposed attack surface. Keep software updated."

    return {
        "device": {
            "id": device["id"],
            "name": device["name"],
            "ip": device["ip"],
            "role": device["role"],
            "os_label": device["os_label"],
            "summary": device["summary"],
        },
        "firewall_hardened": firewall_hardened,
        "ports": ports_result,
        "stats": {
            "total_checked": len(ports_result),
            "open_ports": open_count,
            "filtered_or_closed": len(ports_result) - open_count,
            "high_risk_open": risky_count,
        },
        "recommendation": recommendation,
        "safety_note": "100% simulated topology using fictional RFC 5737 documentation IPs. Zero real network scans performed.",
    }
