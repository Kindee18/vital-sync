import boto3
import sys

def check_s3_encryption():
    print("Checking S3 Buckets for HIPAA Compliance (Encryption)...")
    s3 = boto3.client('s3')
    try:
        buckets = s3.list_buckets()['Buckets']
        for bucket in buckets:
            name = bucket['Name']
            try:
                enc = s3.get_bucket_encryption(Bucket=name)
                print(f"[PASS] Bucket {name} is encrypted.")
            except:
                print(f"[FAIL] Bucket {name} is NOT encrypted! HIPAA violation.")
                return False
        return True
    except Exception as e:
        print(f"Error checking S3: {e}")
        return False

def check_iam_mfa():
    print("Checking IAM Users for MFA...")
    iam = boto3.client('iam')
    try:
        users = iam.list_users()['Users']
        for user in users:
            name = user['UserName']
            mfa = iam.list_mfa_devices(UserName=name)['MFADevices']
            if not mfa:
                print(f"[WARN] User {name} does not have MFA enabled.")
            else:
                print(f"[PASS] User {name} has MFA enabled.")
        return True
    except Exception as e:
        print(f"Error checking IAM: {e}")
        return False

if __name__ == "__main__":
    s3_ok = check_s3_encryption()
    iam_ok = check_iam_mfa()
    
    if s3_ok and iam_ok:
        print("\nOverall HIPAA Compliance Check: PASSED")
        sys.exit(0)
    else:
        print("\nOverall HIPAA Compliance Check: FAILED")
        sys.exit(1)
