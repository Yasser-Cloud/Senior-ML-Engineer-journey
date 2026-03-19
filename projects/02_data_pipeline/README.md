# Data Pipeline Project

> Real-time data pipeline with Spark and Kafka

---

## Project Overview

This project demonstrates data engineering skills learned in Phase 2 (DE Zoomcamp).

**Skills Demonstrated:**
- Docker containerization
- ETL pipeline design
- Data warehousing
- Batch processing with Spark
- Streaming with Kafka

---

## Project Structure

```
02_data_pipeline/
├── README.md
├── docker-compose.yml
├── requirements.txt
│
├── terraform/
│   ├── main.tf
│   └── variables.tf
│
├── pipelines/
│   ├── etl/
│   │   ├── extract.py
│   │   ├── transform.py
│   │   └── load.py
│   ├── batch/
│   │   └── spark_job.py
│   └── streaming/
│       ├── producer.py
│       └── consumer.py
│
├── workflows/
│   └── kestra/
│       └── pipeline.yaml
│
├── sql/
│   ├── create_tables.sql
│   └── queries.sql
│
└── tests/
    └── test_pipeline.py
```

---

## Quick Start

```bash
# Start services with Docker
docker-compose up -d

# Run ETL pipeline
python pipelines/etl/extract.py

# Run Spark job
spark-submit pipelines/batch/spark_job.py

# Run streaming producer
python pipelines/streaming/producer.py

# Run streaming consumer
python pipelines/streaming/consumer.py
```

---

## Requirements Checklist

### Minimum
- [ ] Docker setup
- [ ] ETL pipeline
- [ ] Data warehouse tables
- [ ] Basic tests

### Production
- [ ] Terraform infrastructure
- [ ] Workflow orchestration
- [ ] Batch processing with Spark
- [ ] Streaming with Kafka
- [ ] Monitoring

---

## Key Technologies

| Technology | Purpose |
|------------|---------|
| Docker | Containerization |
| Terraform | Infrastructure as Code |
| Kestra | Workflow orchestration |
| BigQuery | Data warehouse |
| Spark | Batch processing |
| Kafka | Streaming |

---

## Learning Resources

- [DE Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)
- [Spark Documentation](https://spark.apache.org/docs/)
- [Kafka Documentation](https://kafka.apache.org/documentation/)

---

## Notes

Use this space to track your progress and learnings.
