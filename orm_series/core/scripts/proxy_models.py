from core.models import Task,TaskOptions,InProgressModel
def run():

    # tasks = Task.objects.filter(status=TaskOptions.COMPLETED)
    tasks = InProgressModel.objects.all()
    print(tasks)