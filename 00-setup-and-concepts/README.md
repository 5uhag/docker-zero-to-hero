# Module 00: Setup & Concepts

## 🧠 Theory: VMs vs Containers

Before we type any commands, let's understand **why** Docker exists.

### The Old Way: Virtual Machines (VMs)
Imagine you want to run an application. In the VM world, you have:
1.  **Hardware** (Your physical server)
2.  **Host OS** (Windows/Linux)
3.  **Hypervisor** (VMware/VirtualBox)
4.  **Guest OS** (A full copy of Windows/Linux for *each* app)
5.  **Binaries/Libs**
6.  **The App**

This is heavy. Each VM needs its own OS, taking up GBs of space and RAM.

### The New Way: Containers
With Docker, it looks like this:
1.  **Hardware**
2.  **Host OS**
3.  **Docker Engine**
4.  **Binaries/Libs**
5.  **The App**

There is **no Guest OS**. Containers share the Host OS kernel but are isolated from each other. They are lightweight, fast, and portable. It verifies the saying: *"It works on my machine"* becomes *"It works on every machine."*

### Visual Comparison

```mermaid
graph TB
    subgraph VM["Virtual Machine Architecture"]
        VM1["App A"]
        VM2["App B"]
        VM3["App C"]
        VML1["Bins/Libs"]
        VML2["Bins/Libs"]
        VML3["Bins/Libs"]
        VMOS1["Guest OS"]
        VMOS2["Guest OS"]
        VMOS3["Guest OS"]
        HYP["Hypervisor (VMware/VirtualBox)"]
        VHOS["Host OS"]
        VHARDWARE["Hardware"]
        
        VM1 --> VML1 --> VMOS1
        VM2 --> VML2 --> VMOS2
        VM3 --> VML3 --> VMOS3
        VMOS1 --> HYP
        VMOS2 --> HYP
        VMOS3 --> HYP
        HYP --> VHOS --> VHARDWARE
    end
    
    subgraph CONTAINER["Container Architecture"]
        C1["App A"]
        C2["App B"]
        C3["App C"]
        CL1["Bins/Libs"]
        CL2["Bins/Libs"]
        CL3["Bins/Libs"]
        DOCKER["Docker Engine"]
        CHOS["Host OS"]
        CHARDWARE["Hardware"]
        
        C1 --> CL1
        C2 --> CL2
        C3 --> CL3
        CL1 --> DOCKER
        CL2 --> DOCKER
        CL3 --> DOCKER
        DOCKER --> CHOS --> CHARDWARE
    end
```

**Key Difference:** Notice how VMs need a full Guest OS for each application (GBs of overhead), while containers share the Host OS kernel (MBs of overhead).


## 🛠️ Verification: Is Docker Running?

If you are in Codespaces, this is already done for you!
If you are local, make sure Docker Desktop is running.

Open your terminal and run:

```bash
docker version
```

You should see output for both **Client** and **Server**. If you get an error about "Cannot connect to the Docker daemon", your Docker Desktop is probably not running.

Run this to see system info:

```bash
docker info
```

## ✅ Knowledge Check

1.  **True or False:** A container has its own full Operating System including the Kernel.
    <details>
    <summary>Click to reveal</summary>
    False! Containers share the Host OS Kernel. They only contain the application and its dependencies (userspace).
    </details>

2.  **What is the name of the software that runs containers?**
    <details>
    <summary>Click to reveal</summary>
    Docker Engine (or Container Runtime).
    </details>

---
[Next Module: Hello Docker](../01-hello-docker)
