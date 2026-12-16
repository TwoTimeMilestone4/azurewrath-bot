%global commit 2885818

Name:           azurewrath-bot
Version:        1.0.0
Release:        1%{?dist}
Summary:        Discord bot with moderation and message logging
License:        MIT
URL:            https://github.com/TwoTimeMilestone4/azurewrath-bot
Source0:        %{url}/archive/%{commit}.tar.gz
BuildArch:      noarch

Requires:       nodejs
Requires:       npm

%description
Azurewrath is an open-source Discord bot providing moderation commands,
message logging, and utility features. This package installs the application
source and setup documentation. The npm dependencies listed in package.json
must be installed as described in GETTING_STARTED.md before running the bot.

%prep
%setup -q -c -T
tar -xzf %{SOURCE0} --strip-components=1

%build

%install
install -d -m 0755 %{buildroot}%{_datadir}/%{name}
install -m 0644 .env.example package.json bun.lock \
    %{buildroot}%{_datadir}/%{name}/
cp -a src %{buildroot}%{_datadir}/%{name}/

%files
%license LICENSE
%doc README.md GETTING_STARTED.md CONTRIBUTING.md
# Retained as a reference artifact; it targets older sources and is not applied.
%doc Patches-for-Azurewrath/azurewrath-v2.patch
%{_datadir}/%{name}

%changelog
* Wed Dec 16 2026 Azurewrath Bot contributors
- Initial openSUSE package
