# 07 · Fine-tuning

Fine-tuning adapts a base model to a specific tone, format, or domain by training
it on example conversations. This module contains the dataset used to fine-tune a
**Platzi customer-support assistant** that recommends courses and answers student
questions.

> The dataset content is intentionally in **Spanish**, because it reflects real
> Platzi support interactions. Everything else in this repository is in English.

## Dataset

| File | Examples | Purpose |
| --- | --- | --- |
| `data/training_dataset.jsonl` | 1,261 | Teaches the model the assistant's tone and answers. |
| `data/validation_dataset.jsonl` | 271 | Measures generalization during training. |

Each line is one training example in the **chat format** expected by the OpenAI
fine-tuning API — a JSON object with a `messages` array:

```json
{
  "messages": [
    { "role": "system", "content": "Eres un asistente de atención a clientes y estudiantes de Platzi" },
    { "role": "user", "content": "¿Cómo puedo mejorar mis habilidades en JavaScript?" },
    { "role": "assistant", "content": "Para mejorar tus habilidades en JavaScript, te recomendamos el Curso Práctico de JavaScript..." }
  ]
}
```

## Fine-tuning workflow

Upload the files, create a fine-tuning job against a base model, then use the
resulting model ID like any other chat model.

```python
from openai import OpenAI

client = OpenAI()

# 1. Upload the training and validation files.
training_file = client.files.create(
    file=open("data/training_dataset.jsonl", "rb"), purpose="fine-tune"
)
validation_file = client.files.create(
    file=open("data/validation_dataset.jsonl", "rb"), purpose="fine-tune"
)

# 2. Create the fine-tuning job (use any currently supported base model).
job = client.fine_tuning.jobs.create(
    training_file=training_file.id,
    validation_file=validation_file.id,
    model="gpt-4o-mini-2024-07-18",
)

# 3. Poll the job until it finishes and read the resulting model name.
job = client.fine_tuning.jobs.retrieve(job.id)
print(job.status, job.fine_tuned_model)

# 4. Use the fine-tuned model like any other chat model.
response = client.chat.completions.create(
    model=job.fine_tuned_model,
    messages=[{"role": "user", "content": "¿Qué curso me recomiendas para aprender Python?"}],
)
print(response.choices[0].message.content)
```

The same steps are available through the `openai` command-line tool.

> This module ships the dataset and the reference workflow only — it intentionally
> has no runnable script, so real API credits and a trained model stay optional.
