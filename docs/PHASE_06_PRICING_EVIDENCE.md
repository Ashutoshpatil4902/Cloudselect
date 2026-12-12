# Phase 6 pricing evidence follow-up

Sources accessed 2026-12-11. Capacity catalog `2026-12-11.1` and the three original
SKUs remain in use. Pricing revision `2026-12-11.2` updates single-AZ AWS gp3 storage
for both disks. The earlier pricing snapshot is preserved in the accepted Phase 5
revision. [Phase 5 snapshot](https://github.com/Ashutoshpatil4902/Cloudselect/blob/a807cdb9aadb716976b53a056adb96f2eb7f42af/data/pricing.v1.json) · [Current snapshot](../data/pricing.v1.json)

## AWS Ireland gp3

The regional AWS Bulk Price List CSV was read through to completion and filtered to
on-demand gp3 rows. The relevant row has `Region Code=eu-west-1`,
`Location=EU (Ireland)`, `usageType=EU-EBS:VolumeUsage.gp3`, `Product Family=Storage`,
`SKU=TXACT7E3PV6ZX2NM`, `RateCode=TXACT7E3PV6ZX2NM.JRTCKXETXF.6YS6EN2CT7`,
`EffectiveDate=2026-12-01`, `StartingRange=0`, `EndingRange=Inf`, `Unit=GB-Mo`,
and `PricePerUnit=0.0880000000 USD`. This excludes the separate multi-AZ row and
the IOPS and throughput rows. [AWS Ireland regional price list](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/eu-west-1/index.csv)

For direct EC2 gp3, CloudSelect applies the offer amount per provisioned GiB. The EC2
volume API specifies GiB and the AWS EBS team demonstrates the numerical mapping with
100 GiB priced at USD 8.00 at its example base rate. AWS's EMR root-volume notes use
different GB/GiB wording. The examples support the chosen direct EC2 scope, and no
account invoice was obtained. The comparison retains baseline 3,000 IOPS and 125 MiB/s,
with additional provisioned performance outside scope. [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) · [AWS EBS worked example](https://aws.amazon.com/blogs/storage/migrate-your-amazon-ebs-volumes-from-gp2-to-gp3-and-save-up-to-20-on-costs/) · [EMR guide](https://docs.aws.amazon.com/pdfs/emr/latest/ManagementGuide/emr-mgmt.pdf#page=607)

The 100 GB data-disk requirement rounds up to 94 GiB. With a separate 32 GiB boot disk,
both retained for the full month, charges are USD 8.272 and USD 2.816. With original
compute and modeled egress, the complete scoped estimate is USD 52.14. Google Cloud
remains USD 61.86 scoped and Azure remains USD 55.74 partial. All twelve core component
slots now have rates. Azure operations still prevent a complete estimate.

## Egress and Azure operations

| Provider | Observation and remaining assumptions |
| --- | --- |
| AWS | The public 100 GB monthly allowance pools eligible account usage across services and regions. The model assumes the unused allowance is available. The retained regional egress SKU is `FSEU4E6BRE95JTX8` (`EU-DataTransfer-Out-Bytes`, effective 2026-12-01). The first paid tier ends at 10,240 billed GB and is described as 10 TB. Exact bytes per billed GB remain unverified for EC2 egress. The model retains the binary interpretation and labels it. [On-demand data transfer](https://aws.amazon.com/ec2/pricing/on-demand/#Data_Transfer) · [Ireland transfer offer](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/eu-west-1/index.csv) |
| Azure | The public Europe Premium internet egress table lists a first 100 GB free tier. The scope assumes the allowance is available to this workload. Azure documents SSD transaction units and per-hour caps. A request over 256 KiB may count as multiple operations, and applying hourly caps requires workload distribution per disk. Runtime, capacity, and egress do not provide this quantity. Public West Europe E4 LRS operations meter `ce957933-8287-4f8b-83ee-53a5cbe056d9` again returned USD 0.002 per 10,000 (effective 2018-11-01). West Europe B2s Linux meter `15a6938e-e86b-4b1b-9a76-7cce5581553a` again returned USD 0.048 per hour (effective 2025-10-01). The snapshot contains reproducible filters. [Bandwidth](https://azure.microsoft.com/en-us/pricing/details/bandwidth/) · [Disk billing](https://learn.microsoft.com/azure/virtual-machines/disks-understand-billing) |
| Google Cloud | The scope remains Premium Tier from Belgium to European destinations. The Free Tier's outbound allowance applies to qualifying North American origins, so the Belgium model carries no such allowance. [Network pricing](https://cloud.google.com/vpc/network-pricing) · [Free Tier scope](https://cloud.google.com/free/docs/free-cloud-features) |

Scoped estimates retain the Phase 5 topology and exclusions, including public IPv6,
no separately billed IPv4 or snapshots, no extra disk performance or replicas, AWS T3
Standard credit mode, and no account-specific fees or taxes. Different topology,
account allowances, workload measurements, or invoice-level billing may change costs.
Azure B2s replacement remains subject to separate approval.
