# Teacher-student architecture

## Teacher

The teacher receives privileged terrain state that is unavailable at deployment: terrain geometry, friction, and/or other latent variables.

## Student

The student receives a fixed-length sensor-history tensor and estimates a latent representation or control target.

## Distillation

The practical objective is to minimize the discrepancy between teacher and student outputs while retaining the task objective. Separate losses for terrain prediction and control should be logged independently.

## Evaluation

Evaluate with:

- Sensor-history ablations
- Held-out terrain parameters
- Domain randomization
- Latent-estimation error
- Student task return and fall rate

Do not claim successful distillation without held-out evaluation and a no-teacher baseline.
