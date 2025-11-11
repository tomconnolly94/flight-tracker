# base image
FROM python

ARG PROJDIR=/proj-dir

# Set the working directory to $PROJDIR
WORKDIR $PROJDIR

# Copy project files
COPY src/ $PROJDIR
COPY .env $PROJDIR/.env
COPY requirements.txt $PROJDIR/requirements.txt

RUN pip install -r requirements.txt
RUN pip uninstall -y RPI.GPIO 

# run entrypoint script
CMD ["python", "Main.py"]
