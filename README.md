<div align="center">
  <img src="assets/entete.svg" width="100%" alt="iPS : vibe codeur et créatif, front-end et UI/UX, Rust, TypeScript et Tauri, tous mes projets auto-hébergés">
  <p>
    <a href="https://ips.bzh"><img src="https://img.shields.io/badge/Portfolio-ips.bzh-c6ff3d?style=for-the-badge&labelColor=0a0a0a" alt="Portfolio : ips.bzh"></a>
    <a href="https://heyava.fr"><img src="https://img.shields.io/badge/Ava_Music-heyava.fr-1a1a1a?style=for-the-badge&labelColor=0a0a0a" alt="Ava Music : heyava.fr"></a>
    <a href="https://discord.com/users/1179898614013771983"><img src="https://img.shields.io/badge/Discord-ips.bzh-5865f2?style=for-the-badge&logo=discord&logoColor=white&labelColor=0a0a0a" alt="Discord : ips.bzh"></a>
    <a href="https://www.tiktok.com/@ips.bzh"><img src="https://img.shields.io/badge/TikTok-@ips.bzh-1a1a1a?style=for-the-badge&logo=tiktok&logoColor=white&labelColor=0a0a0a" alt="TikTok : @ips.bzh"></a>
  </p>
</div>

### Qui je suis

J'ai commencé à développer il y a deux ans, avec des mods Minecraft. J'ai 18 ans et je vis en France. Je suis développeur web : je conçois des sites, des API en Rust et des applications de bureau multiplateformes. J'auto-héberge tous mes projets sur ma propre infrastructure, et je me forme à la cybersécurité.

### Projets en cours

<details>
<summary><b>Ava Music</b> : un lecteur de musique gratuit et sans pub, dans le navigateur et en application</summary>
<br>
<img src="assets/projets/avamusic.webp" width="64" align="right" alt="Logo d'Ava Music">

C'est mon plus gros projet : je gère le produit, le front-end, le back-end et l'infrastructure. Le serveur est une API en Rust (Axum) avec PostgreSQL. L'interface, en Next.js, sert à la fois au lecteur web et aux applications Windows, macOS et Linux construites avec Tauri, mises à jour automatiquement par des versions signées. Il existe aussi sur Android et iOS. Paroles synchronisées, égaliseur 13 bandes, écoute à plusieurs : le tout est auto-hébergé sur mon infrastructure, derrière un reverse proxy développé avec Pingora.

`Rust` `Axum` `Next.js` `React` `Tauri` `PostgreSQL` `Pingora` → [heyava.fr](https://heyava.fr)

</details>

<details>
<summary><b>S.I.N.C Town</b> : un serveur Minecraft semi-RP, et tout ce qui l'entoure</summary>
<br>
<img src="assets/projets/sinctown.webp" width="64" align="right" alt="Logo de S.I.N.C Town">

Des métiers, de l'immobilier et une économie. Je l'ai fondé et j'en développe la quasi-totalité du code : le site web, le launcher, les comptes liés au jeu, la boutique, le bot Discord, le panneau d'administration et le mod serveur. Toutes ces briques s'appuient sur une API commune en Rust.

`Rust` `Axum` `Tauri` `Vue` `Next.js` `Java` `Fabric` `Discord.js`

</details>

<details>
<summary><b>Homelab</b> : mon infrastructure auto-hébergée, depuis octobre 2026</summary>
<br>

Un VPS, un NAS et plusieurs mini-PC reliés par des tunnels WireGuard. Le trafic arrive sur le VPS, où un reverse proxy que j'ai écrit en Rust avec Pingora sert les certificats et envoie chaque site vers la bonne machine. Sur le réseau local, le NAS fait tourner Ava Music, des mini-PC NixOS hébergent mes sites, un Pi-hole gère le DNS, et un serveur Proxmox supervise chaque machine et chaque site toutes les 30 secondes. Un agent Claude corrige automatiquement les incidents courants.

`Proxmox` `NixOS` `Docker` `WireGuard` `Pingora` `Pi-hole` `Let's Encrypt`

</details>

Déjà livrés : le site de [Solema](https://solemaevent.com), une agence de décoration événementielle, et les serveurs Minecraft SingeTown et Nebulys.

### Langages préférés

<img src="assets/langages.svg" width="100%" alt="Mes langages, en part de mes projets GitHub">

<sub>Part de chaque langage dans mes projets GitHub, les plus gros comptant un peu plus. Mise à jour chaque jour.</sub>

### Ma stack

<img src="assets/stack.svg" width="100%" alt="TypeScript, Rust, Next.js, React, Vue, Tauri, Tailwind CSS, GSAP, Node.js, PostgreSQL, Docker, Proxmox, NixOS, WireGuard, Pi-hole, Cloudflare, Python, Java, Discord.js, Fedora, Figma, Claude">

<details>
<summary>Tout le détail</summary>
<br>

| Domaine | Outils |
|---|---|
| Frameworks | Next.js, React, Vue, Nuxt, Tauri, Tailwind CSS, GSAP, Fabric et NeoForge (mods Minecraft) |
| Serveur et données | Rust (Axum), Node.js (Express), PostgreSQL, SQLite, MariaDB, Discord.js, Python |
| Serveurs et homelab | Proxmox (VM et LXC), Docker, Podman, VPS, GitHub Actions, Velocity |
| Réseau | WireGuard, Pingora, Pi-hole, Cloudflare, zones DNS chez OVH |
| Sécurité | fail2ban, authentification SSH par clés, JWT et 2FA |
| Systèmes | Fedora, NixOS, Ubuntu Server, Windows, UGOS Pro |
| Éditeurs et maquettes | VS Code, VSCodium, IntelliJ IDEA, Figma, Antigravity |
| Modèles d'IA | Claude, GPT, Gemini, GLM, Kimi |

</details>
