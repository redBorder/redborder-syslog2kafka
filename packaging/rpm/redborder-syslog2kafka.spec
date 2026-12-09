Name: redborder-syslog2kafka
Version: %{__version}
Release: %{__release}%{?dist}
BuildArch: noarch
Summary: Package for redborder-syslog2kafka systemd unit running x2kafka.

License: AGPL 3.0
URL: https://github.com/redBorder/redborder-syslog2kafka
Source0: %{name}-%{version}.tar.gz

Requires: x2kafka

%description
%{summary}

%prep
%setup -qn %{name}-%{version}

%build

%install
install -D -m 0644 resources/systemd/redborder-syslog2kafka.service %{buildroot}/usr/lib/systemd/system/redborder-syslog2kafka.service

%pre

%post
systemctl daemon-reload

%files
%defattr(0644,root,root)
/usr/lib/systemd/system/redborder-syslog2kafka.service
%doc

%changelog
* Mon Dec 07 2026 Juan Soto <jsoto@redborder.com> - 1.0.0-1
- first spec version, redborder-syslog2kafka service runs x2kafka and replaces the rsyslog syslog receiver
