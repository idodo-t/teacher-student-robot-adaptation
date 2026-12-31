# Teacher-Student Robot Adaptation

A teacher-student training interface for terrain adaptation: the teacher sees privileged terrain state while the student uses a sensor-history sequence.

```bash
pip install -r requirements.txt
python -m teacher_student.train --epochs 10 --seed 7
pytest -q
```

## Documentation

- [Teacher-student architecture](docs/ARCHITECTURE.md)

This project documents the training interface; real policy distillation requires a compatible robot task, sensor observations, and a training environment.
