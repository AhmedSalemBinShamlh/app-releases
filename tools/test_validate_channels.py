import unittest
from validate_channels import valid_channel

class ChannelTest(unittest.TestCase):
    def setUp(self):
        self.data=dict(schema_version=1,package_id='io.example.app',version_code=1,version_name='1.0.0',release_tag='app-v1.0.0',apk_asset_name='app.apk',sha256='a'*64,signer_sha256='b'*64,size_bytes=10)
    def test_valid(self): self.assertTrue(valid_channel(self.data))
    def test_invalid(self):
        for field,value in [('release_tag','../other'),('apk_asset_name','https://bad/app.apk'),('apk_asset_name','other.zip'),('sha256','bad'),('signer_sha256','bad'),('version_code',True),('version_code',0),('size_bytes',0),('package_id','a/b'),('schema_version',2)]:
            with self.subTest(field=field,value=value): self.assertFalse(valid_channel({**self.data,field:value}))
        self.assertFalse(valid_channel({**self.data,'token':'not-allowed'}))

if __name__=='__main__':unittest.main()
