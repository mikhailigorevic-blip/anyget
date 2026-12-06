; Inno Setup script for anyget (Windows installer)
; Version передаётся снаружи: ISCC /DANYGET_VERSION=x.y.z packaging\anyget.iss
#ifndef ANYGET_VERSION
#define ANYGET_VERSION "0.0.0"
#endif

[Setup]
AppId={{6F2E2C2A-5C31-4E1D-9C3D-2A5B7E7D8A15}
AppName=anyget
AppVersion={#ANYGET_VERSION}
AppVerName=anyget {#ANYGET_VERSION}
AppPublisher=mikhailigorevic-blip
AppPublisherURL=https://github.com/mikhailigorevic-blip/anyget
AppSupportURL=https://github.com/mikhailigorevic-blip/anyget/issues
DefaultDirName={autopf}\anyget
DisableProgramGroupPage=yes
LicenseFile=..\LICENSE
OutputDir=..\dist
OutputBaseFilename=anyget-setup-v{#ANYGET_VERSION}-windows-x86_64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
; Неподписанный установщик: SmartScreen предупредит — это ожидаемо, см. MANIFEST.md

[Tasks]
Name: "addpath"; Description: "Add anyget to PATH (recommended)"; Flags: unchecked

[Files]
Source: "..\dist\anyget.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
; ярлык «anyget» в меню Пуск: запускает локальный web-UI
Name: "{userprograms}\anyget"; Filename: "{app}\anyget.exe"; Parameters: "ui"; Comment: "anyget — one entry, many downloaders"

[Registry]
; PATH — в пользовательскую ветку HKCU, установка без прав администратора
Root: HKCU; Subkey: "Environment"; ValueType: expandsz; ValueName: "Path"; \
    Check: NeedsAddPath(ExpandConstant('{app}')); Tasks: addpath; ValueData: "{olddata};{app}"; \
    Flags: preservestringtype

[Messages]
SelectDirDesc=Where should anyget be installed?
SelectDirLabel3=Setup will install anyget into the following folder.

[Code]
function NeedsAddPath(Param: string): boolean;
var
  OrigPath: string;
  AppDir: string;
begin
  AppDir := ExpandConstant(Param);
  if not DirExists(AppDir) then begin
    Result := True;
    exit;
  end;
  if not RegQueryStringValue(HKEY_CURRENT_USER, 'Environment', 'Path', OrigPath) then begin
    Result := True;
    exit;
  end;
  Result := Pos(';' + Uppercase(AppDir) + ';', ';' + Uppercase(OrigPath) + ';') = 0;
end;
