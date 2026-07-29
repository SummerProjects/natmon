# GX Project — Single-Domain Reverse Proxy Gateway

A small business needs to run three services — a public website, a
private file server, and a private code repository — using only one
internet connection and one public IP address. This project solves
that using an Nginx reverse proxy, subdomain-based routing, and
password protection on the private services.

## Architecture

    Internet / Remote User
              |
              v
    Router (public IP, ports 80/443 only)
              |
              v
    Nginx Reverse Proxy  ---- reads the domain name in each request
       |         |        \
       v         v         v
    Website   File Server   Git Repo
   (public)    (private)   (private)

All four components run as separate Docker containers, defined in
`docker-compose.yml`.

## How routing works

Every request arrives at the same reverse proxy, on the same port.
Nginx reads the *domain name* in each request, not the port, to
decide where to send it:

| Address | Destination | Access |
|---|---|---|
| gxproject.test | Dashboard | Public |
| site.gxproject.test | Website | Public |
| files.gxproject.test | File server | Username + password |
| git.gxproject.test | Git repository | Username + password |

Any request to an unrecognised address, such as the raw IP, is
redirected to the dashboard.

## Quick start

Requirements: Docker Desktop installed and running, local hosts-file
entries configured, and a valid `.htpasswd` file created.

Start all services:

    ./start.sh

The script validates the Docker Compose and Nginx configurations,
recreates the containers, and displays the service URLs.

Once complete, visit: **http://gxproject.test**

## Accessing from other devices on the same network

Add these entries to the other device's hosts file using the IP
address of the computer running Docker:

    <your-ip>  gxproject.test
    <your-ip>  site.gxproject.test
    <your-ip>  files.gxproject.test
    <your-ip>  git.gxproject.test

Hosts-file locations:

- Mac/Linux: `/etc/hosts`
- Windows: `C:\Windows\System32\drivers\etc\hosts`

If the host machine's IP address changes, these entries must be
updated on every device.

## Project structure

    docker-compose.yml     Defines all four containers
    nginx.conf             Reverse proxy routing rules
    .htpasswd              Password file generated locally and ignored by Git
    dashboard/             Landing page
    site/                  Public website content
    files-service/         File server content
    git-service/           Git repository content
    start.sh               Starts and validates all services
    test.sh                Tests routing and authentication
    README.md              Project documentation

## Testing

Run:

    ./test.sh

The test script validates the Nginx configuration and checks that:

- The dashboard returns `200`
- The public website returns `200`
- The file server returns `401` without credentials
- The Git repository returns `401` without credentials

A `401` response is expected for the private services because they
require authentication.

## Known limitations

- Uses plain HTTP, not HTTPS — acceptable for local testing, but a
  real deployment should use HTTPS.
- Uses `.test`, a domain reserved for local testing only — it will
  not resolve on the public internet.
- Requires manual hosts-file entries on each device.
- Requires the host machine to remain on, connected, and running
  Docker Desktop.

## Why this approach

- **One IP serves all three services** — routing is done by domain
  name, not by IP or port.
- **Only one port is exposed** — reducing the attack surface compared
  with exposing each service separately.
- **Sensitive services are protected** — the file server and Git
  repository require authentication, while the website remains public.
- **Startup and testing are automated** — `start.sh` starts the
  environment and `test.sh` verifies it.