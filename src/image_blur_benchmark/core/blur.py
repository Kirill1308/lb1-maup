from PIL import Image, ImageFilter

from image_blur_benchmark.core.models import Task, Result


def apply_blur(task: Task) -> Result:
    try:
        img = Image.open(task.source)
        img = img.filter(ImageFilter.GaussianBlur(task.blur_radius))
        task.destination.parent.mkdir(parents=True, exist_ok=True)
        img.save(task.destination)
        return Result(task)
    except Exception as e:
        return Result(task, error=str(e))
