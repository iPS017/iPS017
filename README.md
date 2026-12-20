<div align="center">
  <img src="assets/entete.svg" width="100%" alt="iPS : vibe codeur et créatif, front-end et UI/UX, Rust, TypeScript et Tauri, j'héberge mes projets moi-même">
  <p>
    <a href="https://ips.bzh"><img src="https://img.shields.io/badge/Portfolio-ips.bzh-c6ff3d?style=for-the-badge&labelColor=0a0a0a" alt="Portfolio : ips.bzh"></a>
    <a href="https://heyava.fr"><img src="https://img.shields.io/badge/Ava_Music-heyava.fr-1a1a1a?style=for-the-badge&labelColor=0a0a0a" alt="Ava Music : heyava.fr"></a>
    <a href="https://discord.com/users/1179898614013771983"><img src="https://img.shields.io/badge/Discord-ips.bzh-5865f2?style=for-the-badge&logo=discord&logoColor=white&labelColor=0a0a0a" alt="Discord : ips.bzh"></a>
    <a href="https://www.tiktok.com/@ips.bzh"><img src="https://img.shields.io/badge/TikTok-@ips.bzh-1a1a1a?style=for-the-badge&logo=tiktok&logoColor=white&labelColor=0a0a0a" alt="TikTok : @ips.bzh"></a>
  </p>
</div>

### Qui je suis

J'ai commencé le code il y a deux ans avec des mods Minecraft. J'ai 18 ans et je vis en France. Aujourd'hui je suis développeur web : je construis des sites, des API en Rust et des applications de bureau. J'en héberge une bonne partie sur mes propres serveurs, et je me forme à la cybersécurité.

### Projets en cours

<details>
<summary><b>Ava Music</b> : un lecteur de musique gratuit et sans pub, dans le navigateur et en application</summary>
<br>
<img src="assets/projets/avamusic.webp" width="64" align="right" alt="Logo d'Ava Music">

C'est mon plus gros projet : je m'occupe du produit, de l'interface, du serveur et de l'hébergement. Le serveur est une API en Rust (Axum) avec PostgreSQL. L'interface, en Next.js, sert à la fois au lecteur web et aux applications Windows, macOS et Linux faites avec Tauri, mises à jour par des versions signées. Il existe aussi sur Android et iPhone. Paroles synchronisées, égaliseur 13 bandes, écoute à plusieurs : tout tourne chez moi, derrière un reverse proxy écrit avec Pingora.

`Rust` `Axum` `Next.js` `React` `Tauri` `PostgreSQL` `Pingora` → [heyava.fr](https://heyava.fr)

</details>

<details>
<summary><b>S.I.N.C Town</b> : un serveur Minecraft semi-RP, et tout ce qui l'entoure</summary>
<br>
<img src="assets/projets/sinctown.webp" width="64" align="right" alt="Logo de S.I.N.C Town">

Des métiers, de l'immobilier et une économie. Je l'ai fondé et j'en écris presque tout le code : le site qui attire les joueurs, le launcher qui installe le bon client, le compte relié au jeu, la boutique, le bot Discord, les outils du staff et le mod du serveur. Toutes ces briques partagent les mêmes données.

`Rust` `Axum` `Tauri` `Vue` `Next.js` `Java` `Fabric` `Discord.js`

</details>

<details>
<summary><b>Homelab</b> : mon infrastructure maison, depuis octobre 2026</summary>
<br>

Un VPS, un NAS et plusieurs mini-PC reliés par des tunnels WireGuard. Le trafic arrive sur le VPS, où un reverse proxy que j'ai écrit en Rust avec Pingora sert les certificats et envoie chaque site vers la bonne machine. Chez moi, le NAS fait tourner Ava Music, des mini-PC NixOS hébergent mes sites, un Pi-hole gère le DNS, et un serveur Proxmox surveille chaque machine et chaque site toutes les 30 secondes. Un agent Claude répare seul les pannes courantes.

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
| Sécurité | fail2ban, SSH par clés, JWT et double authentification |
| Systèmes | Fedora, NixOS, Ubuntu Server, Windows, UGOS Pro |
| Éditeurs et maquettes | VS Code, VSCodium, IntelliJ IDEA, Figma, Antigravity |
| Modèles d'IA | Claude, GPT, Gemini, GLM, Kimi |

</details>

### Mes contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iPS017/iPS017/output/serpent-sombre.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/iPS017/iPS017/output/serpent.svg">
  <img src="https://raw.githubusercontent.com/iPS017/iPS017/output/serpent.svg" width="100%" alt="Un serpent qui mange mes contributions de l'année">
</picture>
