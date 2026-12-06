---
paginate: true
footer: How to Contribute to Debian? · 2011 · Ernesto Crespo
---

<!-- _class: lead -->

# How to Contribute to Debian?

Ernesto Crespo
ecrespo@gmail.com
Debian Venezuela www.debian.org.ve
Presentation released under the GFDL License

---

## Agenda

- What is Debian?
- Debian Social Contract
- Debian Free Software Guidelines
- Objectives
- Organizational Chart
- Some Statistics
- Where to Contribute?
- Package Adoption Process
- Packaging
- Tools to Facilitate Packaging

<!-- Where to continue? | Process to become a New Maintainer | Concept Map. What is needed to become a DD | Debian in the World. | Number of Developers -->

---

## What is Debian?

- Debian began as an initiative of the FSF and its GNU Project
- Ian Murdock took over leadership of the Project in 1993
- The name Debian comes from the names of his wife Debra and Ian
- The goal is to create a completely Free and Universal Operating System
- Its development is carried out by volunteers worldwide

---

## Debian Social Contract

- Debian will remain 100% Free
- We will give back to the Free Software community
- We will not hide problems
- Our priorities are our users and Free Software
- Works that do not meet our free software standards will go to contrib and/or non-free

---

## Debian Guidelines

- Free redistribution
- Source code must be included
- Must allow derived works
- Integrity of the author's source code
- No discrimination against persons or groups
- No discrimination against fields of endeavor
- Distribution of license
- License must not be specific to Debian
- License must not contaminate other software
- Example Licenses: GPL, BSD, and Artistic

---

## Objectives

- Best possible free operating system
- Make software installation easy
- Precompiled, configured, legal, and free
- Dependencies, updates, security
- Make software removal easy
- Which package is responsible for each file
- Ensure that all software works

---

## Organizational Chart

- Leaders
- DPL - Stefano Zacchiroli
- Technical Committee. 1 Chair and 7 members
- Secretary
- Distribution
- Development Projects
- Individual Packages
- Documentation
- List of packages needing help
- APT Team

<!-- GNU/Linux Ports | GNU/Hurd | BSD | Special Configurations | Publicity | Support and Infrastructure | Custom Debian Distribution -->

---

## Some Statistics

- Over 230 million lines of code
- Over 14 thousand packages
- For a private company to develop Debian it would have to invest
- 8 billion dollars!

---

## Where to Contribute?

- Write documentation
- Translate documentation
- Help translate www.debian.org and wiki.debian.org
- Collaborate on mailing lists
- Administer mailing lists
- Report bugs
- Developers
- Maintainers
- Donations
- Monetary

<!-- Development machines and connectivity | Mirror sites | UNESR, ULA, VELUG, CANTV, CNTI -->

---

## General Translations

- Debian Documentation - http://www.debian.org/doc/
- HOWTOs
- Frequently Asked Questions
- Installation manuals
- Other documents
- Help with Debian web pages
- http://www.debian.org/devel/website/
- Debian goes international
- http://www.debian.org/intl/

---

## Donations

- Donations to Software in the Public Interest
- http://www.debian.org/donations
- Monetary donations
- http://www.spi-inc.org/donations
- Equipment and service donations
- http://www.debian.org/misc/equipment_donations
- Debian Venezuela :-p
- Hardware Needed List
- http://www.spi-inc.org/donations
- Partners

<!-- http://www.debian.org/partners/ | Mirrors | http://www.debian.org/mirror/ | Official Mirrors | http://www.debian.org/mirror/official_sponsors -->

---

## Helping on Mailing Lists

- Introduction to mailing lists, code of conduct, and usage
- http://www.debian.org/MailingLists/
- Mailing lists, subscription
- http://www.debian.org/MailingLists/subscribe
- debian-user-spanish
- debian-devel-spanish
- debian-l10n-spanish
- Mailing list archives
- http://lists.debian.org/

---

## What Do You Need to Know to Be a Maintainer/Developer?

- Know Debian's philosophy and principles
- Social Contract
- Guidelines
- DFSG
- Know the requirements a package must meet
- Debian Policy http://www.debian.org/doc/debian-policy/
- Be familiar with the Developer's Reference manual
- http://www.debian.org/doc/packaging-manuals/developers-reference/
- Have a GPG key signed by at least one DD

---

## Debian Policy

---

## Debian New Maintainers' Guide

---

## Debian Developer's Reference

---

## Process for Adopting an Orphaned Package in Debian

- It is the fastest way to adopt an orphaned package
- http://www.debian.org/devel/wnpp/
- Look for a package that interests you
- That runs on the hardware you have
- Send an email stating your intent to adopt the orphaned package
- Create a sid chroot to work on the package
- debootstrap sid sid-root/ http://ftp.debian.org/debian/
- chroot sid-root/
- Download the package source
- apt-get source paquete

<!-- Make the necessary changes | Fix bugs | Edit Changelog, Copyright, Control, rules | Build the package | fakeroot dpkgbuildpackage ­us ­uc | Check the package with linda, lintian, piuparts, pbuilder | Sign the package and send it to your sponsor -->

---

## Packaging Process

- Announce intent to package (ITP)
- Check WNPP for any existing ITPs
- Obtain and unpack the original source code
- Check the license
- Add Debian-specific changes
- Build the Debian source package
- Build Debian binary packages
- Check and fix issues (repeat)

---

## Summary of the Packaging Process

---

## Searching for Orphaned Packages - WNPP

---

## Orphaned Package Report

---

## RFA: Request for Adoption

---

## Package Information

---

## Package Bug Report

---

## Adopting an Orphaned Package

---

## Adoption Processed

---

## Intent to Upload a New Package - ITP:

---

## ITP Processed

---

## debian/changelog

- Changes to the Debian packaging
- In the case of adopting a package, you must
- close the bug that marked it as orphaned
- The "upstream" changelog contains the changes from
- upstream or a summary
- Upstream case
- gnusim8085 (1.2.90-1) unstable; urgency=low
- New upstream release.
- Ernesto Nadir Crespo Avila &lt;ecrespo@debianvenezuela.org&gt; Mon, 07 Aug 2006 19:59:53 -0400:
- Package adoption case:

<!-- nitpic (0.1-9) unstable; urgency=low | New maintainer (closes: #227784). | Fixed "FTBFS with gcc-3.4: default arguments are only permitted for function parameters" | (closes: #287809, #263265). Patch by Andreas Jochens &lt;aj@andaco.de&gt; | Ernesto Nadir Crespo Avila &lt;ecrespo@debianvenezuela.org&gt; Sun, 02 Jan 2005 23:28:09 -0400 -->

---

## debian/control

- Metadata for source and binary packages
- Source: nitpic
- Section: electronics
- Priority: extra
- Maintainer: Ernesto Nadir Crespo Avila &lt;ecrespo@debianvenezuela.org&gt;
- Uploaders: Ana Isabel Delgado Dominguez &lt;anubis@debianvenezuela.org&gt;
- Build-Depends: libx11-dev, libxt-dev, libxaw7-dev, xutils, binutils-dev, binutils
- Standards-Version: 3.6.2
- Package: nitpic
- Architecture: any

<!-- Depends: ${shlibs:Depends} | Description: Simulator for the Microchip PIC16C84 microcontroller | Nitpic is an X-based simulator for the Microchip PIC family of | microcontrollers. It currently supports only the PIC16C84. | This is beta software. -->

---

## debian/rules

- Rules for compiling and building the package
- Technically a Makefile with specific targets:
- build, binary, binary-arch, binary-indep, clean
- Most of the time helper tools are used
- Sometimes very simple, other times very complex
- System integration can be difficult
- build: Compiles the program
- binary: Creates the binary package
- Installs the program under debian/tmp
- Places the packaging metadata in

<!-- debian/tmp/DEBIAN | clean: Cleans the tree -->

---

## Tools to Facilitate Packaging

- debhelper
- Suite of programs to perform common tasks
- Creates the debian/rules file
- dh_installman: Installs manual pages
- cdbs
- Package build system based on Makefile inheritance
- Provides standard rules that can be extended or overridden

---

## Where to Continue?

- http://www.debian.org To learn more
- Developer's Corner
- New Maintainers' pages
- Developer's reference
- http://bugs.debian.org/wnpp
- Follow project discussions
- irc.oftc.net #debian-es, #debian-ve

---

## The Debian Developer's Corner

---

## Debian Wiki

---

## How to Report Bugs?

---

## Bug Tracking

---

## Concept Map. What Is Needed to Become a DD

---

## Debian in the World.

---

## Number of Developers
