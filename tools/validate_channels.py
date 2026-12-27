"""Validate public update metadata; signing and licensing are verified upstream."""
import json, re
from pathlib import Path

FIELDS={'schema_version','package_id','version_code','version_name','release_tag','apk_asset_name','sha256','size_bytes','signer_sha256'}
SAFE=re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,199}\Z')
SHA=re.compile(r'[a-f0-9]{64}\Z')
PACKAGE=re.compile(r'[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z][A-Za-z0-9_]*)+\Z')

def valid_channel(channel):
    if not isinstance(channel, dict) or set(channel)!=FIELDS: return False
    if type(channel['schema_version']) is not int or channel['schema_version']!=1: return False
    for k in ('version_code','size_bytes'):
        if type(channel[k]) is not int or channel[k]<=0: return False
    if channel['version_code']>2100000000: return False
    for k in ('version_name','release_tag','apk_asset_name'):
        if not isinstance(channel[k],str) or not SAFE.fullmatch(channel[k]) or '..' in channel[k]: return False
    if not channel['apk_asset_name'].endswith('.apk'): return False
    for k in ('sha256','signer_sha256'):
        if not isinstance(channel[k],str) or not SHA.fullmatch(channel[k]): return False
    return isinstance(channel['package_id'],str) and bool(PACKAGE.fullmatch(channel['package_id']))

def main():
    channel_dir=Path(__file__).resolve().parents[1]/'channels'
    packages=set(); files=sorted(channel_dir.glob('*.json'))
    for path in files:
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',path.stem),f'Invalid channel name: {path.name}'
        data=json.loads(path.read_text(encoding='utf-8'))
        assert valid_channel(data),f'Invalid manifest: {path.name}'
        assert data['package_id'] not in packages,f'Duplicate application package: {path.name}'
        packages.add(data['package_id'])
    print(f'{len(files)} public manifest(s) passed structural checks; actual APK/activation verified in source publisher.')

if __name__=='__main__':main()
