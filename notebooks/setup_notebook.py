import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

import pyspark
import boto3
import os

def _setup_notebook():
    boto3.setup_default_session(region_name=os.environ["AWS_REGION"])

    sts_client = boto3.client(service_name="sts",\
                              aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],\
                              aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"]\
    )

    assumed_role_object=sts_client.assume_role(
        RoleArn=os.environ["ROLE_ARN"],
        RoleSessionName="RCB"
    )
    os.environ["AWS_ACCESS_KEY_ID"]=assumed_role_object["Credentials"]["AccessKeyId"]
    os.environ["AWS_SECRET_ACCESS_KEY"]=assumed_role_object["Credentials"]["SecretAccessKey"]
    os.environ["AWS_SESSION_TOKEN"]=assumed_role_object["Credentials"]["SessionToken"]

    conf = pyspark.SparkConf().setAll(
        [
            ('spark.hadoop.fs.s3a.endpoint', 'https://s3.eu-west-2.amazonaws.com'),
            ('spark.hadoop.fs.s3a.access.key', assumed_role_object["Credentials"]["AccessKeyId"]),
            ('spark.hadoop.fs.s3a.secret.key', assumed_role_object["Credentials"]["SecretAccessKey"]),
            ('spark.hadoop.fs.s3a.session.token', assumed_role_object["Credentials"]["SessionToken"]),
            ('spark.hadoop.fs.s3a.path.style.access', 'true'),
            ('spark.hadoop.fs.s3a.aws.credentials.provider', 'org.apache.hadoop.fs.s3a.TemporaryAWSCredentialsProvider'),
            ('spark.driver.memory', '6g'),
            ('spark.executor.memory', '6g'),
            ('spark.driver.maxResultSize', '2g'),
            ('spark.driver.memoryFraction', '0.8'),
            ('spark.executor.memoryFraction', '0.8'),
            ("spark.dynamicAllocation.enabled", "true"),
            ("spark.executor.cores", 5),
            ("spark.dynamicAllocation.minExecutors","2"),
            ("spark.dynamicAllocation.maxExecutors","10"),
            ("spark.sql.catalog.glue_catalog", "org.apache.iceberg.spark.SparkCatalog"),
            ("spark.sql.catalog.glue_catalog.catalog-impl", "org.apache.iceberg.aws.glue.GlueCatalog"),
            ("spark.sql.catalog.glue_catalog.warehouse", f"s3://qsretailcube/warehouse/"),
            ("spark.sql.sources.partitionOverwriteMode", "dynamic"),
           
        ]
    )

    sc = SparkContext(conf=conf)
    glue_context = GlueContext(sc)
    job = Job(glue_context)
    spark = glue_context.spark_session
    
    return spark, glue_context, job