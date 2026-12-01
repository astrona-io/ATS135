# Prerequisites

Use astrona and a terminal. Every command runs in a shell on the lab VM (virtual machine), not on your own computer.

Open a shell on the lab VM and move into the lab repository:

```sh
astrona ssh astro-ats-135-lab-010-03-01
cd ~/beacon-135-010-03-01
```

You are logged in as the `student` user. The VM runs Ubuntu 24.04 with Git 2.43.0, the OpenSSH client and `curl`. A small Git server, Gitea, runs inside the VM: HTTP on `http://localhost:3000` and SSH on port `2222`. Your SSH key is already on the server. Nothing you change here touches the Git settings on your own computer.
