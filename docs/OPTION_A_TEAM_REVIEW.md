# Option A: screening ratings for team review

**Status: draft. The team has not approved these ratings.**

The original evidence decision is unchanged. The screening is a second, separate
result. It rates the four non-cost criteria from public documentation, so the
tool can rank options while showing which parts are judgement.

See the [technical review](SCREENING_METHOD.md) and [check-by-check evidence qualifications](SCREENING_CHECKS.csv). A draft No for absent publication means no point, with capability unknown.

## Rules

- **Non-cost rating** = 1 + the number of checks met, out of four.
- **Cost rating** = 5 × lowest feasible cost ÷ this cost, with a minimum of 1.
- **Azure disk operations** assume 10 per second on average while the VM runs. This is a planning assumption, not a measurement. It is used only when the disk operations field is blank.
- **Close call** means another option scored strictly less than 0.10 points of first place.
- **Sustained CPU** uses the 80% threshold already in `dss/rubrics.py`, applied to the requested vCPU count.
- **Certification** stays a condition to verify. The screening never confirms it.

## Results

| Scenario | AWS | Azure | Google | Outcome |
| --- | --- | --- | --- | --- |
| D. Startup | 4.55 | 4.39 | 4.54 | AWS first, close call with Google |
| D, traffic allowance used up | 4.54 | 4.41 | 4.90 | Google leads clearly |
| E. Payment | 4.20 | 4.21 | 4.21 | Azure first by under 0.01, three-way close call |
| E, traffic allowance used up | 4.17 | 4.20 | 4.30 | Google leads clearly, by just over 0.10 |
| F. Growth | – | – | – | All excluded on capacity |
| Default form, $65 cap | 4.50 | 4.13 | 4.36 | AWS leads clearly |

Scenarios A, B and C still exclude every option on budget. The default form now starts at $65 instead of $40.

## How fragile the rankings are

Changing one yes/no answer at a time (45 cases, sustained CPU excluded):

| Case | First place kept | First place changed |
| --- | --- | --- |
| D | 31 | 14 |
| E | 30 | 15 |
| Default form | 34 | 11 |

With 0 Azure operations per second, Azure takes first place in D. With 50, Azure exceeds the $65 cap in E.

## Known weak points

- **Who drafted this.** Claude drafted the checks, answers and code. They become team judgement only after the team has reviewed them.
- **Replaced checks.** Five of the 16 original checks needed real tests, so documentation checks replaced them: size lifecycle, CPU burst, network bandwidth, disk IOPS and browser access.
- **Chosen cut-offs.** The 1 Gbps, 3,000 IOPS and 0.10 close-call values were chosen for this draft. The 3,000 IOPS value equals the AWS and Google baseline and was set after seeing it, which disadvantages Azure.
- **Answers based on missing information.** Azure network bandwidth is "No" because its size page gives no figure. "No retirement announced" for AWS and Google means no notice was seen on the cited page.
- **Google sources rechecked.** Autoscaling, load balancing and snapshot schedules are now confirmed by the page text.
- **Azure B2s is being retired** on 15 November 2028, and Microsoft advises using current sizes for new deployments. It still ranks first in scenario E, where the page shows a retirement notice.

## Checks to review

For each row, open the source and confirm or change the answer in `data/judgement.v1.json`.

### Security fit

| Check | Option | Met | Finding |
| --- | --- | --- | --- |
| The VM can use cloud permissions without stored long-term keys. | AWS t3.medium | Yes | IAM roles give an instance temporary credentials, so no long-term keys are stored on it. [Source](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) |
| The VM can use cloud permissions without stored long-term keys. | Azure B2s | Yes | Managed identities remove the need to store credentials. [Source](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview) |
| The VM can use cloud permissions without stored long-term keys. | Google e2-medium | Yes | An attached service account supplies credentials to workloads on the VM. [Source](https://docs.cloud.google.com/compute/docs/access/service-accounts) |
| Boot and data disks are encrypted at rest without any setup. | AWS t3.medium | No | EBS encryption by default is an account setting that has to be enabled. [Source](https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html) |
| Boot and data disks are encrypted at rest without any setup. | Azure B2s | Yes | Managed OS and data disks are encrypted at rest by default. [Source](https://learn.microsoft.com/en-us/azure/virtual-machines/disk-encryption) |
| Boot and data disks are encrypted at rest without any setup. | Google e2-medium | Yes | Data is encrypted at rest by default. [Source](https://docs.cloud.google.com/docs/security/encryption/default-encryption) |
| The default network rules block SSH from the internet. | AWS t3.medium | Yes | The default security group accepts inbound traffic only from members of the same group. [Source](https://docs.aws.amazon.com/vpc/latest/userguide/default-security-group.html) |
| The default network rules block SSH from the internet. | Azure B2s | Yes | The default network security group rules end with DenyAllInbound. [Source](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview) |
| The default network rules block SSH from the internet. | Google e2-medium | No | The default network includes default-allow-ssh, open to 0.0.0.0/0, until it is removed. [Source](https://docs.cloud.google.com/firewall/docs/firewalls) |
| Administrative activity is logged without any setup. | AWS t3.medium | Yes | CloudTrail event history records management events for 90 days without setup. [Source](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) |
| Administrative activity is logged without any setup. | Azure B2s | Yes | The activity log keeps events for 90 days at no charge. [Source](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log) |
| Administrative activity is logged without any setup. | Google e2-medium | Yes | Cloud Audit Logs provides Admin Activity logs for every project. [Source](https://docs.cloud.google.com/logging/docs/audit) |

### Scalability

| Check | Option | Met | Finding |
| --- | --- | --- | --- |
| The same family offers at least double the vCPU and RAM. | AWS t3.medium | Yes | The T3 family extends to t3.2xlarge with 8 vCPU and 32 GiB. [Source](https://aws.amazon.com/ec2/instance-types/t3/) |
| The same family offers at least double the vCPU and RAM. | Azure B2s | Yes | The B-series extends to B20ms with 20 vCPU and 80 GiB. [Source](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/general-purpose/bv1-series) |
| The same family offers at least double the vCPU and RAM. | Google e2-medium | Yes | The E2 series extends to e2-standard-32 with 32 vCPU. [Source](https://docs.cloud.google.com/compute/docs/general-purpose-machines) |
| A managed service can add and remove identical VMs. | AWS t3.medium | Yes | EC2 Auto Scaling adds and removes instances in a group. [Source](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html) |
| A managed service can add and remove identical VMs. | Azure B2s | Yes | Virtual Machine Scale Sets change the instance count on demand or on a schedule. [Source](https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview) |
| A managed service can add and remove identical VMs. | Google e2-medium | Yes | Managed instance groups can automatically add or delete VMs as load changes. [Source](https://docs.cloud.google.com/compute/docs/autoscaler) |
| Managed load balancing works with that VM group. | AWS t3.medium | Yes | Auto Scaling groups register instances with Elastic Load Balancing. [Source](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html) |
| Managed load balancing works with that VM group. | Azure B2s | Yes | Scale sets manage a group of load-balanced virtual machines. [Source](https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview) |
| Managed load balancing works with that VM group. | Google e2-medium | Yes | An instance group can be added as a load balancer backend. [Source](https://docs.cloud.google.com/compute/docs/instance-groups/adding-an-instance-group-to-a-load-balancer) |
| No retirement has been announced for this VM size. | AWS t3.medium | Yes | No retirement notice appears on the T3 product page. [Source](https://aws.amazon.com/ec2/instance-types/t3/) |
| No retirement has been announced for this VM size. | Azure B2s | No | Microsoft has announced B-series v1 retirement for 15 November 2028. [Source](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/lifecycle/retirements-and-capacity-restrictions) |
| No retirement has been announced for this VM size. | Google e2-medium | Yes | No retirement notice for E2 appears on the machine family page. [Source](https://docs.cloud.google.com/compute/docs/general-purpose-machines) |

### Performance

| Check | Option | Met | Finding |
| --- | --- | --- | --- |
| Documented sustained CPU reaches 80% of the requested vCPU count. | AWS t3.medium | Depends on workload | AWS documents a 20% baseline for each of 2 vCPUs, or 0.4 vCPU sustained. [Source](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-credits-baseline-concepts.html) |
| Documented sustained CPU reaches 80% of the requested vCPU count. | Azure B2s | Depends on workload | Microsoft documents a 20% base performance for this 2 vCPU size, or 0.4 vCPU sustained. [Source](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/general-purpose/bv1-series) |
| Documented sustained CPU reaches 80% of the requested vCPU count. | Google e2-medium | Depends on workload | Google documents that e2-medium sustains 2 vCPUs at 50% each, or 1 vCPU sustained. [Source](https://docs.cloud.google.com/compute/docs/general-purpose-machines) |
| The VM can burst above its sustained CPU level. | AWS t3.medium | Yes | CPU credits let the instance burst above its baseline. [Source](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-credits-baseline-concepts.html) |
| The VM can burst above its sustained CPU level. | Azure B2s | Yes | Banked CPU credits let the VM burst above its base performance. [Source](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/b-series-cpu-credit-model) |
| The VM can burst above its sustained CPU level. | Google e2-medium | Yes | Each vCPU can burst up to 100% of CPU time for short periods. [Source](https://docs.cloud.google.com/compute/docs/general-purpose-machines) |
| The provider publishes at least 1 Gbps for this size. | AWS t3.medium | Yes | The T3 page lists up to 5 Gbps for t3.medium. [Source](https://aws.amazon.com/ec2/instance-types/t3/) |
| The provider publishes at least 1 Gbps for this size. | Azure B2s | No | The size page lists network interfaces but no bandwidth figure for B2s. [Source](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/general-purpose/bv1-series) |
| The provider publishes at least 1 Gbps for this size. | Google e2-medium | Yes | The machine page lists up to 2 Gbps egress for e2-medium. [Source](https://docs.cloud.google.com/compute/docs/general-purpose-machines) |
| The data disk has a documented baseline of at least 3,000 IOPS. | AWS t3.medium | Yes | gp3 includes a 3,000 IOPS baseline. [Source](https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html) |
| The data disk has a documented baseline of at least 3,000 IOPS. | Azure B2s | No | Standard SSD tiers up to E50 list a base of up to 500 IOPS. [Source](https://learn.microsoft.com/en-us/azure/virtual-machines/disks-types) |
| The data disk has a documented baseline of at least 3,000 IOPS. | Google e2-medium | Yes | Balanced Persistent Disk has a 3,000 IOPS baseline per instance. [Source](https://docs.cloud.google.com/compute/docs/disks/performance) |

### Ease of management

| Check | Option | Met | Finding |
| --- | --- | --- | --- |
| An operator can open an SSH session from the web console. | AWS t3.medium | Yes | EC2 Instance Connect opens an SSH session from the console. [Source](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-linux-inst-eic.html) |
| An operator can open an SSH session from the web console. | Azure B2s | Yes | The free Bastion Developer SKU offers SSH from the portal. Microsoft positions it for development and test, and lists West Europe. [Source](https://learn.microsoft.com/en-us/azure/bastion/bastion-sku-comparison) |
| An operator can open an SSH session from the web console. | Google e2-medium | Yes | SSH-in-browser connects from the Google Cloud console. [Source](https://docs.cloud.google.com/compute/docs/connect/ssh-in-browser) |
| Memory use is reported without installing an agent. | AWS t3.medium | No | Memory use is collected through the CloudWatch agent, which has to be installed. [Source](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/metrics-collected-by-CloudWatch-agent.html) |
| Memory use is reported without installing an agent. | Azure B2s | Yes | Available memory is a platform metric for virtual machines. [Source](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/supported-metrics/microsoft-compute-virtualmachines-metrics) |
| Memory use is reported without installing an agent. | Google e2-medium | Yes | Memory use is reported for E2 VMs as a Compute Engine metric. [Source](https://docs.cloud.google.com/monitoring/api/metrics_gcp_c) |
| The provider offers a managed patching service. | AWS t3.medium | Yes | Systems Manager Patch Manager automates operating system patching. [Source](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html) |
| The provider offers a managed patching service. | Azure B2s | Yes | Azure Update Manager manages operating system updates. [Source](https://learn.microsoft.com/en-us/azure/update-manager/overview) |
| The provider offers a managed patching service. | Google e2-medium | Yes | VM Manager includes a patch service. [Source](https://docs.cloud.google.com/compute/vm-manager/docs/patch) |
| Disk or VM backups can run on a schedule. | AWS t3.medium | Yes | Data Lifecycle Manager automates scheduled disk snapshots. [Source](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle.html) |
| Disk or VM backups can run on a schedule. | Azure B2s | Yes | Azure Backup runs VM backups on a chosen schedule. [Source](https://learn.microsoft.com/en-us/azure/backup/backup-azure-vms-introduction) |
| Disk or VM backups can run on a schedule. | Google e2-medium | Yes | Snapshot schedules back up disks automatically. [Source](https://docs.cloud.google.com/compute/docs/disks/about-snapshot-schedules) |
