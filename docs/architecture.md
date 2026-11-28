# Architecture

## AWS deployment design (planned, not deployed)

```mermaid
flowchart LR
  T[Terraform modules] -. provisions .-> EC
  T -. provisions .-> IAM
  T -. provisions .-> CW
  T -. provisions .-> SNS
  subgraph AWS["AWS account / selected region"]
    subgraph VPC["Existing default VPC"]
      EC["EC2 instances: no public IPv4, no inbound rules"]
    end
    IAM["Read-only monitoring IAM policy"]
    CW["CloudWatch metrics, dashboard and alarms"]
    SNS["SNS email topic"]
    EC -->|CPU and status metrics| CW
    CW -->|Alarm transitions| SNS
  end
  P["Local Python / Boto3"] -->|Describe instances and status| EC
  P -->|Get metric statistics| CW
  IAM -. authorized principal .-> P
  SNS --> E["Confirmed email subscriber"]
  P --> R["Local CSV reports and logs"]
```

EC2 uses Amazon Linux 2023, encrypted gp3 root disks and IMDSv2. Terraform uses an existing default VPC, not a newly provisioned private subnet. The security group allows outbound IPv4 and no inbound rules. The IAM policy may optionally be attached to an existing role; the runtime principal must be authorized separately. CloudWatch alerts independently of Python.

## Application workflow

```mermaid
flowchart TD
  A["Start Python CLI"] --> B{"--demo?"}
  B -->|Yes| C["Local simulated EC2 and CloudWatch"]
  B -->|No| D["Boto3 clients via AWS credential chain"]
  C --> E["Discover tagged instances"]
  D --> E
  E --> F{"Next instance?"}
  F -->|Yes| G{"Running?"}
  G -->|Yes| H["Read status checks and latest CPU"]
  G -->|No| I["Classify NOT_RUNNING"]
  H --> J["Analyze health and metric age"]
  H -. API error .-> K["Mark ERROR and continue"]
  J --> L["Log and collect result"]
  I --> L
  K --> L
  L --> F
  F -->|No| M["Generate timestamped CSV"]
  M --> N["Return 1 if any ERROR; otherwise 0"]
```

Fatal configuration, discovery or report failures also return nonzero. The offline path uses the same discovery, metric parsing, health analysis and reporting functions as live mode.
