# SPDX-FileCopyrightText: 2026-2027 project516 <project516@project516.dev>
#
# SPDX-License-Identifier: GPL-3.0-or-later

Name:           numberguessinggame
Version:        0.1.14
Release:        1%{?dist}
Summary:        A simple number guessing game

License:        GPL-3.0-or-later
URL:            https://github.com/Project516/NumberGuessingGame
Source0:        game.jar

BuildArch:      noarch
Requires:       java-17-openjdk-headless

%description
A simple number guessing game where you try to guess a randomly
generated number. The game features both a user-friendly graphical
user interface (GUI) and a classic console mode. High scores are
tracked and stored persistently.

%prep
# No prep needed for prebuilt JAR

%build
# No build needed for prebuilt JAR

%install
rm -rf %{buildroot}

# Create directories
mkdir -p %{buildroot}%{_datadir}/games/%{name}
mkdir -p %{buildroot}%{_bindir}

# Install JAR file
install -m 644 %{SOURCE0} %{buildroot}%{_datadir}/games/%{name}/game.jar

# Create wrapper script
cat > %{buildroot}%{_bindir}/%{name} <<'EOF'
#!/bin/sh
# Wrapper script to launch Number Guessing Game
java -jar %{_datadir}/games/%{name}/game.jar "$@"
EOF

chmod 755 %{buildroot}%{_bindir}/%{name}

%files
%{_bindir}/%{name}
%{_datadir}/games/%{name}/game.jar

%changelog
* Thu Dec 10 2026 project516 <project516@project516.dev> - 0.1.14-1
- Package and app versions now match the release
- Security update to Guava 33.8.0 and other dependency updates

* Fri Nov 20 2026 project516 <project516@project516.dev> - 0.1.13-1
- Add an AppImage build
- Bundled JREs include the fix for CVE-2026-114938

* Fri Jul 24 2026 project516 <project516@project516.dev> - 0.1.12-1
- Dependency updates and typo fixes

* Tue Dec 03 2024 project516 <project516@project516.dev> - 1.0.0-1
- Initial Fedora package release
