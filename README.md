# Лабораторная работа 2: От кода до Kubernetes: деплоим веб-приложение

Сквозной путь развертывания веб-приложения: от локального кода, через контейнеризацию в Docker и Compose, до оркестрации в кластере Kubernetes (Minikube).

## Архитектура проекта

Приложение состоит из бэкенд-сервиса на Flask и веб-сервера Nginx, выступающего в качестве reverse proxy.
Деплой осуществляется в двух режимах:
1. **Docker Compose**: для локальной разработки.
2. **Kubernetes (Minikube)**: для имитации продакшн-окружения.

```
[Пользователь] --> [Nginx (Порт 80)] --> [Flask App (Порт 5000)]
                                 или
[Пользователь] --> [K8s Service (NodePort 30080)] --> [Pods (Flask App)]
```

---

## Запуск через Docker Compose

1. Соберите и запустите сервисы:
   ```bash
   docker compose up -d --build
   ```
2. Проверьте работоспособность:
   ```bash
   curl http://localhost
   curl http://localhost/health
   ```
3. Остановите контейнеры:
   ```bash
   docker compose down
   ```

---

## Развертывание в Kubernetes (Minikube)

1. Запустите Minikube:
   ```bash
   minikube start
   ```
2. Подключите Docker CLI к демону Minikube:
   ```bash
   eval $(minikube docker-env)
   ```
3. Соберите образ приложения внутри Minikube:
   ```bash
   docker build -t devops-lab:v1 ./app
   ```
4. Примените манифесты Kubernetes:
   ```bash
   kubectl apply -f k8s/deployment.yaml
   kubectl apply -f k8s/service.yaml
   ```
5. Получите URL для доступа к сервису:
   ```bash
   minikube service devops-lab-service --url
   ```
6. Выполните несколько запросов и убедитесь в балансировке (будут возвращаться разные `hostname`):
   ```bash
   curl <minikube-service-url>
   ```

---

## Полезные команды отладки K8s

* Просмотр подов: `kubectl get pods`
* Описание пода: `kubectl describe pod <pod-name>`
* Логи пода: `kubectl logs <pod-name>`
* Масштабирование: `kubectl scale deployment devops-lab --replicas=4`
