Name:           perl-Text-Diff
Version:        1.45
Release:        1%{?dist}
Summary:        Perform diffs on files and record sets
Summary(ru):    Утилиты diff для файлов и наборов записей

# RU: В дистрибутиве смешанные лицензии по файлам, поэтому выражение составное.
# EN: The distribution contains mixed per-file licensing, hence a composite expression.
License:        (GPL-1.0-or-later OR Artistic-1.0-Perl) AND (GPL-2.0-or-later OR Artistic-1.0-Perl) AND MIT
URL:            https://metacpan.org/release/Text-Diff
Source0:        https://cpan.metacpan.org/authors/id/N/NE/NEILB/Text-Diff-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Algorithm::Diff) >= 1.19
BuildRequires:  perl(Carp)
BuildRequires:  perl(constant)
BuildRequires:  perl(Data::Dumper)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(IO::File)
BuildRequires:  perl(strict)
BuildRequires:  perl(Test)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(utf8)
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)

Requires:       perl(Algorithm::Diff) >= 1.19

# RU: Убираем “недоописанные” автозависимости (часто прилетает без версии).
# EN: Exclude under-specified auto-requires (often comes without a version).
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(Algorithm::Diff\\)$

%description
Text::Diff provides a basic set of services akin to the GNU diff utility. It is
not as feature complete as GNU diff, but it is better integrated with Perl and
is available on all platforms. It is often faster than shelling out to a system
diff for small inputs, and generally slower on larger ones.

%description -l ru
Text::Diff предоставляет базовый набор возможностей, похожий на GNU diff, но в
виде Perl-библиотеки. Он не стремится быть таким же “комбайном”, как GNU diff,
зато лучше интегрирован с Perl и доступен на всех платформах. На небольших
входных данных часто быстрее запуска внешнего /usr/bin/diff, а на больших —
обычно медленнее.

%prep
%setup -q -n Text-Diff-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%{__make} pure_install DESTDIR=%{buildroot}
find %{buildroot} -type f -name .packlist -delete

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 1.45-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
