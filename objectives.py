# Change these three lines (plus DOMAINS and GROUPS) to build a practice exam for another certification.
EXAM = "AZ-802"
EXAM_TITLE = "Administering Windows Server"
STUDY_GUIDE = "https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-802"

# Source: STUDY_GUIDE (fetched 2026-12-28)
# Allocation: D1 106 (21%), D2 58 (12%), D3 58 (12%), D4 58 (12%), D5 81 (16%), D6 58 (12%), D7 81 (16%) = 500,
# midpoints of the official weight ranges (22.5 / 12.5 / 12.5 / 12.5 / 17.5 / 12.5 / 17.5), normalized.
DOMAINS = {
    "1": ("Deploy and manage AD DS", "20-25%"),
    "2": ("Manage Windows Server instances and workloads in a hybrid environment", "10-15%"),
    "3": ("Manage virtual machines", "10-15%"),
    "4": ("Implement and manage an on-premises and hybrid networking infrastructure", "10-15%"),
    "5": ("Manage storage and file services", "15-20%"),
    "6": ("Secure Windows Server infrastructure", "10-15%"),
    "7": ("Monitor and troubleshoot Windows Server environments", "15-20%"),
}
# group id: (title, questions per objective, objectives)
GROUPS = {
    "1.1": ("Deploy and manage domain controllers", 8, [
        "Deploy and manage domain controllers locally",
        "Deploy and manage domain controllers in Azure",
        "Deploy Read-Only Domain Controllers (RODCs)",
        "Manage account security on an RODC",
        "Manage and troubleshoot Flexible Single-Master Operations (FSMO) roles"]),
    "1.2": ("Configure and manage multi-site, multi-domain, and multi-forest environments", 8, [
        "Configure domain and forest trust relationships",
        "Configure and manage AD DS sites",
        "Configure and manage AD DS replication"]),
    "1.3": ("Create and manage AD DS security principals", 8, [
        "Create and manage AD DS users and groups",
        "Manage users and groups in multi-domain or multi-forest environments",
        "Select and manage service accounts"]),
    "1.4": ("Manage Windows Server by using domain-based Group Policies", 9, [
        "Implement Group Policy",
        "Implement Group Policy preferences"]),
    "2.1": ("Configure remote management for Windows Server instances in a hybrid environment", 7, [
        "Deploy and manage Windows Admin Center on-premises and in the Azure portal",
        "Configure remote management by using PowerShell, including double-hop and Just Enough Administration (JEA)",
        "Configure and manage remote Secure Shell (SSH)",
        "Configure and manage remote desktop access"]),
    "2.2": ("Manage Windows Server instances and workloads by using Azure services in a hybrid environment", 6, [
        "Implement Azure Arc-enabled Windows Server instances",
        "Implement device configuration by using Azure Arc",
        "Deploy Azure services with virtual machine (VM) extensions on non-Azure machines",
        "Manage updates by using Azure Update Manager",
        "Create and run Azure Automation runbooks"]),
    "3.1": ("Manage Hyper-V and guest VM", 3, [
        "Enable Enhanced Session Mode",
        "Manage VMs remotely by using PowerShell, PowerShell Direct, and SSH Direct for Linux guests",
        "Enable nested virtualization",
        "Configure VM memory settings",
        "Configure integration services",
        "Configure device assignment",
        "Configure GPU partitioning",
        "Manage VM checkpoints",
        "Implement high availability for Hyper-V VMs",
        "Manage Hyper-V virtual hard disks",
        "Configure Hyper-V network adapter",
        "Configure network interface card (NIC) teaming on the Hyper-V host and VM",
        "Configure Hyper-V Virtual Switch",
        "Configure Hyper-V Replica"]),
    "3.2": ("Manage Windows Server VMs in Azure", 3, [
        "Manage storage for Windows Server VMs in Azure",
        "Manage capacity, including resizing and VM scale sets",
        "Manage availability sets and zones",
        "Manage just-in-time (JIT) VM access and Azure Bastion",
        "Manage Azure Virtual Machines network configuration"]),
    "4.1": ("Implement on-premises and hybrid name resolution", 5, [
        "Integrate domain name system (DNS) with AD DS",
        "Create and manage DNS zones and records",
        "Configure DNS forwarding and conditional forwarding",
        "Configure DNS name resolution in a hybrid environment",
        "Implement DNS policies",
        "Implement DNS security extensions (DNSSEC)"]),
    "4.2": ("Manage IP addressing in on-premises and hybrid scenarios", 5, [
        "Implement and configure the Dynamic Host Configuration Protocol (DHCP) server role",
        "Troubleshoot IP addressing in hybrid environments",
        "Create and manage DHCP scopes",
        "Create IP reservations",
        "Implement high availability for DHCP"]),
    "5.1": ("Configure and manage Azure Files", 4, [
        "Create and manage Azure file shares",
        "Manage permissions for Azure file shares",
        "Configure and manage Azure File Sync",
        "Monitor Azure File Sync",
        "Migrate Distributed File System (DFS) to Azure File Sync",
        "Migrate from file shares to Azure Files"]),
    "5.2": ("Configure and manage Windows Server file shares", 4, [
        "Configure access to Windows Server file shares",
        "Configure File Server Resource Manager (FSRM)",
        "Implement and configure DFS",
        "Configure Server Message Block (SMB) over QUIC",
        "Configure SMB settings and management"]),
    "5.3": ("Configure Windows Server storage", 3, [
        "Configure disks and volumes",
        "Configure and manage Storage Spaces",
        "Implement and manage Storage Spaces Direct",
        "Configure and manage Storage Replica",
        "Configure Data Deduplication",
        "Configure SMB direct (SMB over Remote Direct Memory Access [RDMA])",
        "Configure Storage QoS",
        "Select and configure file systems, including NTFS and ReFS",
        "Configure and manage iSCSI",
        "Manage BitLocker Drive Encryption",
        "Manage and recover encrypted volumes"]),
    "6.1": ("Secure Windows Server operating system", 3, [
        "Configure and manage exploit protection",
        "Configure and manage Application Control for Windows",
        "Configure and manage Credential Guard",
        "Configure Microsoft Defender SmartScreen",
        "Implement operating system security by using Group Policies",
        "Manage Windows Server security baseline by using OSConfig",
        "Implement Windows Local Administrator Password Solution",
        "Configure and manage Defender for Servers",
        "Manage Windows Firewall, including connection security rules"]),
    "6.2": ("Secure AD DS", 3, [
        "Configure password policies",
        "Implement Microsoft Entra Password Protection for AD DS",
        "Manage protected users",
        "Harden domain controllers",
        "Restrict access to domain controllers",
        "Configure security options for user accounts",
        "Configure security options for built-in administrative groups",
        "Manage AD delegation",
        "Manage authentication protocols and methods for AD DS"]),
    "7.1": ("Monitor by using Windows Server tools and Azure services", 4, [
        "Monitor by using Performance Monitor",
        "Create and configure data collector sets",
        "Monitor servers and configure alerts by using Windows Admin Center",
        "Analyze by using the System Insights feature of Windows Server",
        "Manage event logs",
        "Configure data collection rules for Azure Monitor",
        "Create alerts",
        "Monitor Azure Virtual Machines performance by using VM Insights"]),
    "7.2": ("Troubleshoot Windows Server issues", 4, [
        "Troubleshoot connectivity issues",
        "Troubleshoot name resolution",
        "Troubleshoot Windows Update",
        "Troubleshoot Time service",
        "Troubleshoot performance issues",
        "Troubleshoot VM and Azure Arc extension issues",
        "Troubleshoot disk encryption issues",
        "Troubleshoot storage issues"]),
    "7.3": ("Troubleshoot Active Directory", 2, [
        "Restore objects from AD Recycle Bin",
        "Recover AD database by using Directory Services Restore Mode",
        "Recover SYSVOL",
        "Troubleshoot AD replication",
        "Troubleshoot on-premises AD",
        "Troubleshoot Kerberos and authentication issues",
        "Troubleshoot secure channel and computer account trust issues"]),
}
TOTAL = 500  # question bank size; validate.py and build.py check against it
# Exceptions to the per-group count so the total is exactly TOTAL.
OVERRIDE = {
    "3.2.1": 4,
    "4.1.1": 6, "4.1.2": 6, "4.1.3": 6,
    "5.3.1": 4, "5.3.2": 4, "5.3.3": 4, "5.3.4": 4,
    "6.1.1": 4, "6.1.2": 4, "6.1.3": 4, "6.1.4": 4,
    "7.3.1": 3, "7.3.2": 3, "7.3.3": 3,
}


def objectives():
    """{objective id: (text, target count)}"""
    out = {}
    for g, (_, n, objs) in GROUPS.items():
        for i, text in enumerate(objs, 1):
            oid = f"{g}.{i}"
            out[oid] = (text, OVERRIDE.get(oid, n))
    return out


if __name__ == "__main__":
    o = objectives()
    by_dom = {d: sum(n for k, (_, n) in o.items() if k[0] == d) for d in DOMAINS}
    print(len(o), "objectives,", sum(n for _, n in o.values()), "questions", by_dom)
    assert sum(n for _, n in o.values()) == TOTAL
    for g, (title, n, objs) in GROUPS.items():
        print(g, title, [o[f"{g}.{i}"][1] for i in range(1, len(objs) + 1)])
