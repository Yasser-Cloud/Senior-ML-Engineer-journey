# Phase 2: Data Engineering with DE Zoomcamp

> Build production-grade data pipelines for ML systems

**Duration:** 2 months (10 weeks)
**Primary Resource:** [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)
**Difficulty:** Intermediate

---

## Learning Objectives

By the end of this phase, you will be able to:

- [ ] Containerize applications with Docker
- [ ] Manage infrastructure with Terraform
- [ ] Build ETL pipelines with orchestration tools
- [ ] Work with data warehouses (BigQuery)
- [ ] Process large datasets with Apache Spark
- [ ] Build real-time streaming pipelines with Kafka

---

## Prerequisites Check

Before starting, ensure you have:

- [ ] Completed Phase 1 (Production ML)
- [ ] Docker installed
- [ ] GCP account (free tier is fine)
- [ ] Basic SQL knowledge
- [ ] Python programming skills

---

## Learn from Real Systems

As you progress through this phase, you'll learn patterns used by top companies:

| Company | What You'll Learn | Key Result |
|---------|------------------|------------|
| **Netflix** | Spark batch processing, data pipelines | Petabytes processed daily |
| **Uber** | Real-time streaming with Kafka | 1M+ events/second |
| **Airbnb** | Data quality and orchestration | 10,000+ DAGs managed |
| **DoorDash** | Real-time data infrastructure | Sub-second data freshness |

**Why This Matters:** ML systems are only as good as their data. These companies built data infrastructure that powers world-class ML.

See detailed case studies in:
- [Forecasting Systems](../system_design/case_studies/forecasting.md)
- [Recommendations](../system_design/case_studies/recommendations.md)

---

## Course Structure

DE Zoomcamp is organized into 7 modules:

```
Module 1: Containerization and Infrastructure
   - Docker and Docker Compose
   - Terraform basics
   - GCP setup

Module 2: Workflow Orchestration
   - Data Lakes
   - Kestra workflows

Module 3: Data Warehousing
   - BigQuery
   - Partitioning and clustering
   - ML in BigQuery

Module 4: Analytics Engineering (SKIP - not priority)

Module 5: Data Platforms (OPTIONAL)

Module 6: Batch Processing
   - Apache Spark
   - DataFrames and SQL

Module 7: Streaming
   - Kafka
   - Kafka Streams
   - Schema management
```

---

## What to Skip

Since you are an ML Engineer (not a Data Engineer), you can skip:

- **Module 4: Analytics Engineering** - dbt and analytics focus, not needed for ML
- **Module 5: Data Platforms** - Optional, can return later if interested

Focus on:
- Modules 1, 2, 3, 6, 7 - Core data engineering skills for ML

---

## Weekly Schedule

### Week 1: Docker Fundamentals

**Goals:**
- Understand containerization
- Work with Docker and Docker Compose
- Run services in containers

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Docker basics | 2h | [Module 1](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/01-docker-terraform) |
| Wed | Docker Compose | 2h | Run PostgreSQL in Docker |
| Fri | Practice with more containers | 2h | Your practice |
| Sat | Build your own Dockerfile | 3h | Your project |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Commands to Run:**
```bash
# Run PostgreSQL in Docker
docker run -it \
  -e POSTGRES_USER="root" \
  -e POSTGRES_PASSWORD="root" \
  -e POSTGRES_DB="ny_taxi" \
  -v $(pwd)/ny_taxi_postgres_data:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:13

# Connect with pgcli
pgcli -h localhost -p 5432 -u root -d ny_taxi
```

**Key Concepts:**
- Containers vs VMs
- Docker images and containers
- Docker Compose for multi-container apps
- Volume mounting

**Deliverables:**
- [ ] Docker installed and working
- [ ] PostgreSQL running in Docker
- [ ] Understanding of containerization

---

### Real-World Example: Netflix's Container Strategy

**Problem:** Need to run thousands of microservices reliably at scale.

**Solution:** Adopted Docker containers with custom orchestration layer.

**Results:**
- 70% infrastructure cost reduction
- Faster deployments (minutes vs hours)
- Improved reliability and isolation

**What You'll Build:** Containerized data pipeline similar to Netflix's approach.

---

### Week 2: Terraform and GCP

**Goals:**
- Set up GCP account
- Learn Infrastructure as Code
- Deploy resources with Terraform

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | GCP setup | 2h | GCP Console |
| Wed | Terraform basics | 2h | Module 1 |
| Fri | Write Terraform configs | 2h | Your code |
| Sat | Deploy infrastructure | 3h | Your Terraform |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Key Commands:**
```bash
# Initialize Terraform
terraform init

# Plan changes
terraform plan

# Apply changes
terraform apply

# Destroy resources
terraform destroy
```

**Key Concepts:**
- GCP services (GCS, BigQuery, Compute Engine)
- Infrastructure as Code
- Terraform providers and resources
- State management

**Deliverables:**
- [ ] GCP account set up
- [ ] Terraform configurations written
- [ ] Resources deployed to GCP

---

### Week 3-4: Workflow Orchestration

**Goals:**
- Understand workflow orchestration
- Build ETL pipelines with Kestra
- Schedule and monitor workflows

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Orchestration concepts | 2h | [Module 2](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/02-workflow-orchestration) |
| Wed | Kestra setup | 2h | Install and run Kestra |
| Fri | Build first workflow | 2h | Your workflow |
| Sat | Complete ETL pipeline | 4h | Your pipeline |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Kestra Setup:**
```bash
# Run Kestra with Docker
docker run --pull always -p 8080:8080 --rm kestra/kestra:latest server standalone
```

**Key Concepts:**
- Workflow orchestration
- DAGs (Directed Acyclic Graphs)
- Task dependencies
- Scheduling and backfills

**Deliverables:**
- [ ] Kestra running locally
- [ ] ETL workflow built
- [ ] Pipeline scheduled

---

### Real-World Example: Airbnb's Data Orchestration

**Problem:** Managing 10,000+ data pipelines with complex dependencies.

**Solution:** Built Airflow-based orchestration with custom operators.

**Results:**
- 10,000+ DAGs managed successfully
- 99.9% pipeline reliability
- Clear visibility into data lineage

**What You'll Build:** ETL pipeline with orchestration similar to Airbnb's approach.

---

### Week 5-6: Data Warehousing

**Goals:**
- Work with BigQuery
- Understand partitioning and clustering
- Write efficient SQL queries

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | BigQuery basics | 2h | [Module 3](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/03-data-warehouse) |
| Wed | Partitioning and clustering | 2h | Your queries |
| Fri | Data modeling | 2h | Your design |
| Sat | Build analytics tables | 4h | Your warehouse |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Key SQL Patterns:**
```sql
-- Create partitioned table
CREATE TABLE dataset.table
(
  column1 STRING,
  column2 INT64,
  date_column DATE
)
PARTITION BY date_column
CLUSTER BY column1;

-- Efficient query
SELECT column1, COUNT(*)
FROM dataset.table
WHERE date_column BETWEEN '2024-01-01' AND '2024-12-31'
GROUP BY column1;
```

**Key Concepts:**
- Columnar storage
- Partitioning strategies
- Clustering for performance
- Cost optimization

**Deliverables:**
- [ ] BigQuery tables created
- [ ] Partitioned tables working
- [ ] Efficient queries written

---

### Week 7-8: Batch Processing with Spark

**Goals:**
- Understand Apache Spark
- Process large datasets with DataFrames
- Write Spark SQL queries

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Spark introduction | 2h | [Module 6](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/06-batch) |
| Wed | Spark DataFrames | 2h | Your code |
| Fri | Spark SQL | 2h | Your queries |
| Sat | Build batch pipeline | 4h | Your pipeline |
| Sun | Review and plan | 1h | Update TRACKING.md |

**PySpark Code:**
```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .master("local[*]") \
    .appName("test") \
    .getOrCreate()

df = spark.read.parquet("data.parquet")
df.show()

df.registerTempTable("data")
result = spark.sql("""
    SELECT column1, COUNT(*)
    FROM data
    GROUP BY column1
""")
```

**Key Concepts:**
- RDD vs DataFrames
- Lazy evaluation
- Transformations and actions
- Spark UI for debugging

**Deliverables:**
- [ ] Spark running locally
- [ ] DataFrame operations working
- [ ] Batch job completed

---

### Real-World Example: Netflix's Spark Processing

**Problem:** Need to process petabytes of viewing data daily for ML features.

**Solution:** Built Spark-based batch processing pipeline with custom optimizations.

**Results:**
- Petabytes processed daily
- Hours vs days for batch jobs
- Cost-effective at scale

**What You'll Build:** Spark batch pipeline for ML feature computation.

---

### Week 9-10: Streaming with Kafka

**Goals:**
- Understand streaming concepts
- Work with Kafka
- Build real-time pipeline

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Kafka introduction | 2h | [Module 7](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/07-streaming) |
| Wed | Kafka producers/consumers | 2h | Your code |
| Fri | Kafka Streams | 2h | Your streams |
| Sat | Build streaming pipeline | 4h | Your pipeline |
| Sun | Phase retrospective | 1h | Update TRACKING.md |

**Kafka Commands:**
```bash
# Start Zookeeper
zookeeper-server-start.sh config/zookeeper.properties

# Start Kafka broker
kafka-server-start.sh config/server.properties

# Create topic
kafka-topics.sh --create --topic test --bootstrap-server localhost:9092

# Produce messages
kafka-console-producer.sh --topic test --bootstrap-server localhost:9092

# Consume messages
kafka-console-consumer.sh --topic test --from-beginning --bootstrap-server localhost:9092
```

**Key Concepts:**
- Topics and partitions
- Producers and consumers
- Consumer groups
- At-least-once vs exactly-once

**Deliverables:**
- [ ] Kafka running locally
- [ ] Producer and consumer working
- [ ] Streaming pipeline built

---

### Real-World Example: Uber's Real-Time Streaming

**Problem:** Need real-time data for ETA prediction, fraud detection, and surge pricing.

**Solution:** Built Kafka-based streaming infrastructure processing 1M+ events/second.

**Results:**
- 1M+ events processed per second
- Sub-second data freshness
- Powers real-time ML predictions

**What You'll Build:** Streaming pipeline similar to Uber's real-time infrastructure.

---

## Project Requirements

Complete the project in `projects/02_data_pipeline/`:

### Minimum Requirements
- [ ] ETL pipeline with orchestration
- [ ] Data warehouse tables
- [ ] Batch processing with Spark
- [ ] README with setup instructions

### Stretch Goals
- [ ] Real-time streaming pipeline with Kafka
- [ ] Terraform infrastructure
- [ ] Integration with ML model

---

## Key Technologies

| Technology | Purpose | Documentation |
|------------|---------|---------------|
| Docker | Containerization | https://docs.docker.com/ |
| Terraform | Infrastructure as Code | https://developer.hashicorp.com/terraform/docs |
| Kestra | Workflow orchestration | https://kestra.io/docs |
| BigQuery | Data warehouse | https://cloud.google.com/bigquery/docs |
| Spark | Batch processing | https://spark.apache.org/docs/ |
| Kafka | Streaming | https://kafka.apache.org/documentation/ |

---

## Cost Management

### GCP Free Tier
- BigQuery: 1 TB queries/month free
- Cloud Storage: 5 GB free
- Compute Engine: e2-micro free

### Cost Tips
- Stop instances when not in use
- Use preemptible VMs for batch jobs
- Set budget alerts
- Clean up resources after learning

---

## Common Issues

### Issue: Docker not starting
**Solution:** Ensure Docker Desktop is running and you have enough RAM allocated.

### Issue: Terraform state locked
**Solution:** Run `terraform force-unlock <LOCK_ID>` if you are sure it is safe.

### Issue: Spark out of memory
**Solution:** Increase driver/executor memory or reduce partition size.

### Issue: Kafka connection refused
**Solution:** Check that both Zookeeper and Kafka broker are running.

---

## Assessment Criteria

You are ready for Phase 3 when you can answer:

- [ ] How do you containerize an application?
- [ ] What is Infrastructure as Code?
- [ ] How do you build an ETL pipeline?
- [ ] How do you process large datasets with Spark?
- [ ] How do you build a streaming pipeline?

---

## Next Steps

After completing this phase:

1. **Update TRACKING.md** - Mark all items complete
2. **Integrate with Phase 1 project** - Connect data pipeline to ML model
3. **Start Phase 3** - Move to Production LLMs

---

## Resources

- [DE Zoomcamp GitHub](https://github.com/DataTalksClub/data-engineering-zoomcamp)
- [DE Zoomcamp Videos](https://www.youtube.com/playlist?list=PL3MmuxUbc_hJed7dXYoJw8DoCuVHhGEQb)
- [Docker Documentation](https://docs.docker.com/)
- [Terraform Documentation](https://developer.hashicorp.com/terraform/docs)
- [Kestra Documentation](https://kestra.io/docs)
- [BigQuery Documentation](https://cloud.google.com/bigquery/docs)
- [Spark Documentation](https://spark.apache.org/docs/)
- [Kafka Documentation](https://kafka.apache.org/documentation/)

---

**Good luck with Phase 2! Remember to update your progress in TRACKING.md weekly.**
