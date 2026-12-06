---
paginate: true
footer: Distributed Configuration Management · VI Cayapa Canaima 2012
---

<!-- _class: lead -->

# VI Cayapa Canaima Barinas 2012

Distributed Configuration Management for the Canaima Platform
Ernesto Crespo @_seraph1

---

## Agenda

- Centralized vs. distributed version control
- What is Etckeeper?
- What is Mercurial?
- Basic Mercurial commands · Etckeeper
- Installation and configuration · Initializing etckeeper
- First commit · Status and log
- Modifying a file and reflecting changes in Mercurial
- Viewing file diffs, revisions, reverting changes. Pushing to a central repository

---

## Centralized vs. Distributed Version Control

---

## Version Control Systems

- Centralized
- CVS
- Subversion
- Distributed
- Mercurial Git Bazaar Darcs

---

## Etckeeper

- Collection of tools that allow storing the /etc directory in a distributed version control repository.
- Automatically records changes at the end of the package installation or upgrade process via dpkg, apt, rpm, or yum.
- Project homepage: http://kitenet.net/~joey/code/etckeeper/ Keeps a history of files stored in /etc for:
- Documentation: Log messages are attached to configuration file changes as documentation.
- Troubleshooting: Allows recovering configurations
- in /etc that were accidentally deleted or when a service configuration was damaged.

---

## Etckeeper

- Keeps a history of files stored in /etc for:
- Configuration documentation: Log messages are attached to configuration file changes as documentation.
- Troubleshooting: Allows recovering configurations in /etc that were accidentally deleted or when a service configuration was damaged.

---

## Etckeeper

- Supports several distributed version control systems such as:
- Git Mercurial Bazaar Darcs
- This presentation uses the Mercurial version control system

---

## Mercurial

- Cross-platform distributed version control system for software developers.
- Implemented primarily in Python. Uses SSH and/or HTTP to access repositories.
- Can be used for document version control, Debian packaging, configuration file versioning, and software development.

---

## Basic Mercurial Commands

- List commands: hg
- Clone a repo: hg clone http://bitbucket.org/ecrespo/pyloro/ View log: hg log
- Repository status: hg status Update a repository: hg update Commit: hg commit - m “Cambio de fecha”
- Push changes: hg push http://bitbucket.org/ecrespo/pyloro/

---

## Installation and Configuration

- Installing etckeeper and mercurial
- apt- get install etckeeper mercurial
- Configuration
- Edit /etc/etckeeper/etckeeper.conf
- Uncomment VCS="hg" Comment out the remaining VCS options. Add the user option:
- HG_COMMIT_OPTIONS="- u ecrespo@gmail.com "
- Configure Mercurial: Edit /etc/mercurial/hgrc
- Add: [ui]
- username = ecrespo@gmail.com

---

## Initializing etckeeper

- Remove any previous initial version control tracking on the /etc directory
- etckeeper uninit
- Initialize version control with Mercurial for etckeeper
- etckeeper init
- adding xdg/xfce4/panel/systray- 4.rc adding xdg/xfce4/panel/xfce4- menu- 5.rc
- adding xdg/xfce4/xfconf/xfce- perchannel-xml/xfce4-keyboard-shortcuts.xml adding xdg/xfce4/xfconf/xfce- perchannel-xml/xfce4-session.xml
- adding xdg/xfce4/xfconf/xfce- perchannel-xml/xsettings.xml adding xdg/xfce4/xinitrc
- adding xml/catalog
- adding xml/docbook-xml.xml adding xml/docbook-xsl.xml adding xml/rarian-compat.xml adding xml/sgml-data.xml adding xml/xml-core.xml

---

## First Commit

- etckeeper commit "Inicializacion del control de versiones"
- Install a Debian package:
- apt- get install lighttpd
- adding lighttpd/conf- available/15- fastcgi-php.conf adding lighttpd/conf- available/90-debian- doc.conf adding lighttpd/conf-available/README
- adding lighttpd/lighttpd.conf adding logrotate.d/lighttpd adding rc0.d/K01lighttpd
- adding rc1.d/K01lighttpd adding rc2.d/S20lighttpd adding rc3.d/S20lighttpd adding rc4.d/S20lighttpd adding rc5.d/S20lighttpd adding rc6.d/K01lighttpd

---

## Status and Log

- Status of the /etc/ directory
- hg status /etc/
- M ../etc/.etckeeper
- Log of the /etc/ directory
- hg log /etc/
- changeset: 1:ba22869a3179
- tag: user: date:
- tip ecrespo@gmail.com
- Wed Jul 27 22:02:27 2011 - 0430
- summary: changeset:

<!-- committing changes in /etc after apt run 0:f2a3f337ecc0 | user: date: summary: | ecrespo@gmail.com | Wed Jul 27 21:54:21 2011 - 0430 | Inicializacion del control de versiones -->

---

## Modifying a File and Recording the Change in the VCS

- Edit /etc/hosts, add a host:
- Commit:
- etckeeper commit "Se elimina el dominio del host jewel en /etc/hosts" /etc/hosts
- Check log:
- hg log /etc/
- changeset: 2:6efc1189bd8b
- tag: user: date:
- tip ecrespo@gmail.com
- Wed Jul 27 22:08:25 2011 - 0430
- summary: Se elimina el dominio del host jewel en /etc/hosts changeset: 1:ba22869a3179

<!-- user: date: | ecrespo@gmail.com | Wed Jul 27 22:02:27 2011 - 0430 | summary: committing changes in /etc after apt run changeset: 0:f2a3f337ecc0 | user: date: summary: | ecrespo@gmail.com | Wed Jul 27 21:54:21 2011 - 0430 | Inicializacion del control de versiones -->

---

## Viewing File Differences

- File differences in the /etc/ directory:
- hg diff /etc/
- diff - r 6efc1189bd8b hosts
- - - a/hosts Wed Jul 27 22:08:25 2011 - 0430
- +++ b/hosts Wed Jul 27 22:13:41 2011 - 0430
- @@ -1,6 +1,6 @@
- 127.0.0.1 localhost
- 127.0.1.1 jewel jewel
- +127.0.0.1 sofia sofia
- # The following lines are desirable for IPv6 capable hosts

<!-- ::1 ip6- localhost ip6-loopback | fe00::0 ip6-localnet | After running the commit and diff again, changes are no longer shown because they were committed to the repository: | etckeeper commit "Agregado el nombre sofia al host 127.0.0.1 en el archivo /etc/hosts" | /etc/hosts -->

---

## Reviewing the Log

- When viewing the log, the host change appears:
- hg log /etc/
- changeset: 3:452065708a7e
- tag: user: date:
- tip ecrespo@gmail.com
- Wed Jul 27 22:16:13 2011 - 0430
- summary: Agregado el nombre sofia al host 127.0.0.1 en el archivo /etc/hosts changeset: 2:6efc1189bd8b
- user: date:
- ecrespo@gmail.com
- Wed Jul 27 22:08:25 2011 - 0430

<!-- summary: Se elimina pdvsa.com del host jewel en /etc/hosts changeset: 1:ba22869a3179 | user: date: | ecrespo@gmail.com | Wed Jul 27 22:02:27 2011 - 0430 | summary: committing changes in /etc after apt run changeset: 0:f2a3f337ecc0 | user: date: summary: | ecrespo@gmail.com | Wed Jul 27 21:54:21 2011 - 0430 | Inicializacion del control de versiones -->

---

## Viewing Changes Between Revisions

- View changes between revision 1 and 2 of /etc/hosts:
- hg diff - r 1 - r 2 /etc/hosts
- diff - r ba22869a3179 - r 6efc1189bd8b hosts
- - - a/hosts Wed Jul 27 22:02:27 2011 - 0430
- +++ b/hosts Wed Jul 27 22:08:25 2011 - 0430
- @@ - 1,5 +1,5 @@
- localhost jewel.dst.pdvsa.com
- jewel
- 127.0.0.1
- 127.0.1.1

<!-- +127.0.1.1 | jewel jewel | # The following lines are desirable for IPv6 capable hosts | ::1 ip6- localhost ip6-loopback -->

---

## Reverting Changes

- Revert change from version 3 to 2:
- hg revert -r 2 /etc/hosts
- Final /etc/hosts file:
- 127.0.0.1 localhost
- 127.0.1.1 jewel jewel
- # The following lines are desirable for IPv6 capable hosts
- ::1 ip6- localhost ip6-loopback fe00::0 ip6-localnet
- ff00::0 ip6-mcastprefix ff02::1 ip6-allnodes ff02::2 ip6-allrouters

---

## Pushing the /etc Repository to a Public Central Server (Bitbucket)

- Push to Bitbucket:
- hg push https://bitbucket.org/ecrespo/configuracion-jewel http authorization required
- realm: Bitbucket.org HTTP user: ecrespo
- password:
- pushing to https://bitbucket.org/ecrespo/configuracion-jewel searching for changes
- remote: adding changesets
- remote: adding manifests remote: adding file changes
- remote: added 4 changesets with 5764 changes to 5759 files remote: bb/acl: ecrespo is allowed. accepted payload.

---

## Commits on Bitbucket

---

## Files on Bitbucket

---

## Pushing the Repository to a Centralized Mercurial Server via SSH

- It is necessary to install on the central server machine: etckeeper, mercurial, and ssh
- apt- get install etckeeper mercurial openssh-server
- Configure etckeeper and mercurial as explained. Initialize etckeeper:
- etckeeper init
- Perform the first commit:
- etckeeper commit “Inicialización del control de versiones”
- Create the SSH key and copy it to the SSH server:
- ssh- keygen -t rsa -C “ ecrespo@gmail.com ” -f ernesto- identity

---

## Pushing the Repository to a Centralized Mercurial Server via SSH

- Copy the public key to the SSH server:
- scp hg-ernesto-identity.pub ernesto@IP- servidor :.ssh
- Log in to the server
- Add the public key to the authorized_keys file:
- cd .ssh
- cat hg-ernesto-identity.pub &gt;&gt; authorized_keys
- On the machine that will access the server, create the .ssh/config file, adding the host, user, and private key to use for the SSH connection:
- host IP- servidor user ernesto
- IdentityFile ~/.ssh/hg-ernesto- identity

---

## Pushing the Repository to a Centralized Mercurial Server via SSH

- Verify that you can access the server using the public key:
- ssh IP-servidor -i ~/.ssh/hg-ernesto-identity -l ernesto
- Clone the /etc directory into the user's home directory (on the server machine):
- hg clone /etc/ conf-equipo- servidor
- Change the owner and group of the newly cloned repository:
- chown -R ernesto.ernesto conf-equipo- servidor
- Now clone the server configuration onto the client machine:
- hg clone ssh://ernesto@IP-servidor/repo/conf-equipo- servidor/
- Updates between local and remote repositories can be performed periodically via cron

---

## Proposal

- Have a centralized configuration server using Git, Mercurial, or Bazaar.
- Each VM in the project must use etckeeper.
- Create an RSA key for SSH and upload the public key to the server.
- Place scripts in cron to automate repository updates to the main server.
- It is also necessary to know which services each VM manages and its critical data in order to back them up, so a machine can be recovered or cloned as quickly and easily as possible.

---

## References:

- Etckeeper with Git:
- http://sysadmin.vazqueznanini.com.ar/herramientas/etckeeper
- Etckeeper with Bazaar:
- http://www.howtoforge.com/using- version-control- for-your- etc-directory-with-etckeeper- and- bazaar-on-debian-squeeze
- Etckeeper with Mercurial:
- http://ernesto-ecrespo.blogspot.com/2011/07/gestionar-los-archivos-de-configuracion.html
- Mercurial tutorial:
- http://ernesto-ecrespo.blogspot.com/2009/04/control-de-versiones-con-mercurial.html
- Sharing Mercurial repositories:
- http://ernesto-ecrespo.blogspot.com/2011/12/compartir-repositorios-mercurial-por.html

---

## Contact

- Blog: http://ernesto-ecrespo.blogspot.com Twitter: @_seraph1
- Email: ecrespo@gmail.com

---

## Credits and License

- Content by: Ernesto Crespo http://ernesto-ecrespo.blogspot.com License: Creative Commons
- OpenOffice.org template by: Raphaël Hertzog
- http://raphaelhertzog.com/go/ooo- template License: GPL- 2+
- Background image by: Alexis Younes “ayo” http://www.73lab.com
- License: GPL- 2+
