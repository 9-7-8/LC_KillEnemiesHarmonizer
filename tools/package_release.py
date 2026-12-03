"""python -I tools/package_release.py
Builds release/Kill_Enemies_Harmonizer-<version>.zip, laid out like a Thunderstore package so mod managers can import it.
For now it's only for a GitHub release (her rule, 2026-12-02: nothing goes to Thunderstore). It never posts anything. Build the mod first:
dotnet build -c Release src/KillEnemiesHarmonizer
and package the DLL that passed our game checks (don't build again after them). The Release DLL must hold no test code:
this checks its types and decompiled code with ilspycmd. With --check it stops before making the zip.

The store page is README.md, with badges added, so the two always match."""
import glob
import json
import os
import re
import struct
import subprocess
import sys
import zipfile

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'Kill_Enemies_Harmonizer'
# the public GitHub repo
REPO = 'https://github.com/9-7-8/LC_KillEnemiesHarmonizer'
WARNING = "**This hasn't been tested with more than one player.**"


def at(*parts):
    return os.path.join(R, *parts)


def read(*parts):
    with open(at(*parts), encoding='utf8') as f:
        return f.read()


def need(ok, why):
    if not ok:
        sys.exit('NOT PACKAGED: ' + why)


src = at('src', 'KillEnemiesHarmonizer')
version = re.search(r'<Version>([0-9.]+)</Version>', read('src', 'KillEnemiesHarmonizer', 'KillEnemiesHarmonizer.csproj')).group(1)
need(f'Version = "{version}"' in read('src', 'KillEnemiesHarmonizer', 'Plugin.cs'), 'Plugin.cs has another version')
need(re.search(rf'^## {re.escape(version)}$', read('release', 'CHANGELOG.md'), re.M), 'no changelog entry for ' + version)
need('c.Bind("General", "Enabled", true,' in read('src', 'KillEnemiesHarmonizer', 'Settings.cs'), "it's off by default")
r = subprocess.run([sys.executable, '-I', at('tools', 'check_readme.py')], capture_output=True, text=True, encoding='utf8')
need(r.returncode == 0, 'check_readme.py failed:\n' + r.stdout)

readme = read('README.md')
need(readme.startswith('# Kill Enemies Harmonizer\n\n'), 'the README starts differently')
need(WARNING in readme[:2500], 'the multiplayer warning has to be near the top of the README')
style = 'style=flat-square&labelColor=1d1f24'
badges = '\n'.join((
    f'![Lethal Company: v81](https://img.shields.io/badge/Lethal%20Company-v81-3f9b57?{style})',
    f'![players: not tested by hand yet](https://img.shields.io/badge/players-not%20tested%20by%20hand%20yet-c9822b?{style})',
    f'[![needs: BepInEx 5](https://img.shields.io/badge/needs-BepInEx%205-3f9b57?{style})](https://thunderstore.io/c/lethal-company/p/BepInEx/BepInExPack/)',
    f'[![licence: GPL-3.0](https://img.shields.io/badge/licence-GPL--3.0-3f9b57?{style})](https://www.gnu.org/licenses/gpl-3.0.html)'))
page = readme.replace('# Kill Enemies Harmonizer\n\n', f'# Kill Enemies Harmonizer\n\n{badges}\n\n', 1)
if '\n## Building\n' in page:  # players don't need to build it
    start, end = page.index('\n## Building\n'), page.index('\n## Licence\n')
    page = page[:start] + page[end:]

manifest = {
    'name': NAME,
    'version_number': version,
    'website_url': REPO,
    'description': "For modpacks: makes mods that change what happens when an enemy dies work together (drops, bodies, corpse removers, death animations). Does nothing on its own. Not tested by hand yet.",
    'dependencies': ['BepInEx-BepInExPack-5.4.2305'],
}
need(len(manifest['description']) <= 250, f"the description has {len(manifest['description'])} characters")
with open(at('release', 'icon.png'), 'rb') as f:
    need(struct.unpack('>II', f.read(24)[16:24]) == (256, 256), 'the icon must be 256x256')

dll = os.path.join(src, 'bin', 'Release', 'netstandard2.1', 'KillEnemiesHarmonizer.dll')
for f in glob.glob(os.path.join(src, '*.cs')) + glob.glob(os.path.join(src, '*.csproj')) + [os.path.join(src, 'roster.json')]:
    need(os.path.getmtime(dll) >= os.path.getmtime(f), f'build again: {os.path.basename(f)} is newer than the DLL')

# no test harness, self-test or test-driver code in a release (her rule, 2026-12-02)
types = subprocess.run(['ilspycmd', '-l', 'c', dll], capture_output=True, text=True, encoding='utf8')
need(types.returncode == 0, 'ilspycmd failed: ' + types.stderr[-300:])
classes = [t[6:] for t in types.stdout.splitlines() if t.startswith('Class ')]
test_types = [t for t in classes if re.search(r'Test|Driver|Harness|Smoke', t)]
need(not test_types, 'test code in the release DLL: ' + ', '.join(test_types))
need(len(classes) > 10, 'ilspycmd listed no classes')
# and in the decompiled code: the Modpack Builder smoke test's flags and files, or a self-test of our own
code = subprocess.run(['ilspycmd', dll], capture_output=True, text=True, encoding='utf8')
need(code.returncode == 0 and 'class Plugin' in code.stdout, 'ilspycmd could not decompile the DLL: ' + code.stderr[-300:])
found = sorted(set(re.findall(r'--mb-|mb-kill|mb-smoke|SelfTest|self-test|TestLog', code.stdout)))
need(not found, 'test code in the release DLL: ' + ', '.join(found))
print(f'  {len(classes)} classes in the DLL, none for tests')
if '--check' in sys.argv:  # stop before making the zip
    sys.exit(0)

out = at('release', f'{NAME}-{version}.zip')
inside = 'BepInEx/plugins/KillEnemiesHarmonizer/KillEnemiesHarmonizer.dll'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('manifest.json', json.dumps(manifest, indent=2))
    z.writestr('README.md', page)
    z.write(at('release', 'icon.png'), 'icon.png')
    z.write(at('release', 'CHANGELOG.md'), 'CHANGELOG.md')
    z.write(at('LICENSE'), 'LICENSE')
    z.write(dll, inside)
problems = []
with zipfile.ZipFile(out) as z:
    if set(z.namelist()) != {'manifest.json', 'README.md', 'icon.png', 'CHANGELOG.md', 'LICENSE', inside}:
        problems.append(f'the wrong files are in it: {z.namelist()}')  # nothing from the game or other mods
    for i in z.infolist():
        data = z.read(i).lower()
        for word in ('is' + 'abe', 'ix' + 'ora'):
            if word.encode() in data or word.encode('utf-16-le') in data:
                problems.append(f'{i.filename} has a private name in it')
        print('  ', i.filename, i.file_size)
if problems:
    os.remove(out)
    need(False, '; '.join(problems))
print(f"PACKAGE {out} ({os.path.getsize(out) // 1024} KB). The description has {len(manifest['description'])} characters, and there are no private names")
