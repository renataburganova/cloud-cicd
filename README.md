# GitHub Actions CI/CD

## 1. Описание проекта

Проект демонстрирует настройку CI/CD для Flask API с использованием GitHub Actions и Docker.

При отправке изменений в GitHub автоматически запускаются следующие этапы:

1. **Static Analysis** — проверка качества кода с помощью Ruff.
2. **Automated Tests** — запуск автоматических тестов с помощью Pytest.
3. **Build and Push Docker Image** — сборка Docker-образа и публикация в Docker Hub.

## 2. Ссылки на проект

- **GitHub:** https://github.com/renataburganova/cloud-cicd
- **GitHub Actions:** https://github.com/renataburganova/cloud-cicd/actions
- **Docker Hub:** https://hub.docker.com/r/rbrgnv/cloud-cicd

## 3. Требования для запуска

Перед началом работы убедитесь, что на компьютере установлены:

- Git;
- Docker Desktop (Windows/macOS) или Docker Engine (Linux);
- доступ к интернету.

Для проверки приложения через HTTP рекомендуется также иметь `curl` или использовать браузер.

## 4. Получение проекта

Откройте терминал и выполните:

```bash
git clone https://github.com/renataburganova/cloud-cicd.git
cd cloud-cicd
```

## 5. Проверка CI/CD в GitHub Actions

Откройте страницу:

https://github.com/renataburganova/cloud-cicd/actions

Выберите последний запуск workflow и проверьте результаты:

- **Static Analysis** — завершился успешно;
- **Automated Tests** — завершился успешно;
- **Build and Push Docker Image** — завершился успешно.

Если все этапы отмечены зелёным цветом, workflow выполнился без ошибок.

## 6. Получение Docker-образа

Готовый Docker-образ опубликован в Docker Hub:

`rbrgnv/cloud-cicd:latest`

Чтобы скачать его на свой компьютер, выполните:

```bash
docker pull rbrgnv/cloud-cicd:latest
```

## 7. Запуск приложения

После загрузки образа выполните:

```bash
docker run -d -p 5000:5000 --name cloud-cicd rbrgnv/cloud-cicd:latest
```

После запуска Flask API будет доступен по адресу:

http://localhost:5000

## 8. Проверка работы приложения

Проверьте основной endpoint:

```bash
curl http://localhost:5000/
```

Проверьте endpoint состояния приложения:

```bash
curl http://localhost:5000/health
```

Если приложение отвечает на запросы, контейнер работает корректно.

Также можно открыть адреса `http://localhost:5000/` и `http://localhost:5000/health` непосредственно в браузере.

## 9. Остановка и удаление контейнера

После завершения проверки выполните:

```bash
docker stop cloud-cicd
docker rm cloud-cicd
```

При необходимости скачанный образ можно удалить:

```bash
docker rmi rbrgnv/cloud-cicd:latest
```

## 10. Результаты проекта

В результате настройки проекта реализованы:

- автоматическая проверка качества кода с помощью Ruff;
- автоматическое тестирование с помощью Pytest;
- автоматическая сборка Docker-образа;
- публикация Docker-образа в Docker Hub;
- возможность запуска Flask API в Docker-контейнере на другом компьютере.

Для подтверждения работоспособности проекта можно проверить успешные запуски GitHub Actions, наличие опубликованного образа в Docker Hub и ответы API на HTTP-запросы.