# Используем Alpine Linux
FROM alpine:3.19

# Устанавливаем SSH сервер и Python пакеты через apk
RUN apk add --no-cache \
    openssh-server \
    openssh-sftp-server \
    python3 \
    py3-pip \
    py3-requests \
    && rm -rf /var/cache/apk/*

# Создаем пользователя для SSH
RUN adduser -D -h /home/user user && \
    echo "user:password" | chpasswd

# Копируем приложение
WORKDIR /app

# Копируем основной скрипт
COPY main.py .
COPY . .

# Даем права на выполнение
RUN chmod +x main.py

# Настройка SSH
RUN mkdir -p /var/run/sshd && \
    ssh-keygen -A && \
    sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin no/' /etc/ssh/sshd_config && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config && \
    echo "AllowUsers user" >> /etc/ssh/sshd_config

# Создаем скрипт входа
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Создаем .profile для автозапуска приложения
RUN echo '#!/bin/sh' > /home/user/.profile && \
    echo 'echo "🌤️  Добро пожаловать в CLI приложение прогноза погоды!"' >> /home/user/.profile && \
    echo 'echo "ℹ️  Для выхода введите: выход или Ctrl+D"' >> /home/user/.profile && \
    echo 'python3 /app/main.py' >> /home/user/.profile && \
    chmod +x /home/user/.profile && \
    chown user:user /home/user/.profile

# Открываем порт SSH
EXPOSE 22

ENTRYPOINT ["/entrypoint.sh"]
CMD ["/usr/sbin/sshd", "-D"]