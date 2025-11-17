# base image
FROM python:3.12

ARG PROJDIR=/proj-dir

# Set the working directory to $PROJDIR
WORKDIR $PROJDIR

# Copy project files
COPY src/ $PROJDIR
COPY .env $PROJDIR/.env
COPY requirements.txt $PROJDIR/requirements.txt

# RUN pip install --upgrade pip
RUN pip install -r requirements.txt
RUN pip uninstall -y RPI.GPIO
RUN pip install rpi-lgpio

# run entrypoint script
CMD ["python", "Main.py"]
