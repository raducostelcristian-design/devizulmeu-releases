"""Publish public binaries using the workflow's short-lived repository token."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

REPO='raducostelcristian-design/devizulmeu-releases'


def gh(*args,check=True):
    return subprocess.run(['gh',*args,'--repo',REPO],check=check,capture_output=True,text=True)


def validate(folder):
    manifest=json.loads((folder/'latest.json').read_text(encoding='utf-8'))
    version=manifest['version'];filename=manifest['filename']
    if not re.fullmatch(r'\d+\.\d+\.\d+',version): raise ValueError('Invalid version')
    if filename!='Setup-DevizulMeu-'+version+'.exe': raise ValueError('Invalid installer name')
    expected=f'https://github.com/{REPO}/releases/download/v{version}/{filename}'
    if manifest.get('url')!=expected: raise ValueError('Installer URL does not match the release')
    if not re.fullmatch('[a-f0-9]{64}',manifest.get('sha256','')): raise ValueError('Invalid SHA-256')
    installer=folder/filename
    if hashlib.sha256(installer.read_bytes()).hexdigest()!=manifest['sha256']: raise ValueError('Installer checksum failed')
    with installer.open('rb') as binary:
        if binary.read(2)!=b'MZ': raise ValueError('Not a Windows executable')
    return manifest


def main():
    folder=Path('payload');manifest=validate(folder);version=manifest['version'];tag='v'+version
    latest=gh('release','view','--json','tagName',check=False)
    if latest.returncode==0:
        latest_tag=json.loads(latest.stdout)['tagName']
        if re.fullmatch(r'v\d+\.\d+\.\d+',latest_tag) and tuple(map(int,latest_tag[1:].split('.')))>tuple(map(int,version.split('.'))):
            raise RuntimeError('A newer stable version is already published.')
    existing=gh('release','view',tag,'--json','isDraft',check=False)
    if existing.returncode==0 and not json.loads(existing.stdout)['isDraft']:
        with tempfile.TemporaryDirectory() as temp:
            gh('release','download',tag,'--pattern','latest.json','--dir',temp)
            if json.loads((Path(temp)/'latest.json').read_text())!=manifest: raise RuntimeError('Published releases are immutable; use a new version.')
        print(tag+' already published with the same manifest.');return
    notes=folder/'NOTES.md'
    assets=[str(folder/manifest['filename']),str(folder/'latest.json')]
    if existing.returncode==0:
        gh('release','upload',tag,*assets,'--clobber')
    else:
        gh('release','create',tag,*assets,'--draft','--target',os.environ['GITHUB_SHA'],'--title','DevizulMeu '+version,'--notes-file',str(notes))
    with tempfile.TemporaryDirectory() as temp:
        gh('release','download',tag,'--pattern','*','--dir',temp)
        if validate(Path(temp))!=manifest: raise RuntimeError('Uploaded assets do not match the prepared release.')
    gh('release','edit',tag,'--draft=false','--latest')
    if tuple(map(int,version.split('.'))) >= (1,0,4):
        gh('release','edit','v1.0.2','--prerelease','--latest=false','--title','DevizulMeu 1.0.2 (înlocuit)','--notes','Versiune înlocuită. Descărcați ultima versiune stabilă; kitul corectat include datele necesare conexiunii HTTPS.',check=False)
    print('Published '+tag+' after verifying both uploaded assets.')


if __name__=='__main__': main()
