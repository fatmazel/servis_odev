# RectangleArea Servisi (ROS 2)

Bir dikdörtgenin genişlik ve yüksekliğini alıp alanını döndüren ROS 2 servisi.

- **alan_interfaces**: `RectangleArea.srv` arayüzü
- **alan_py**: Servisi sunan `area_server` ve çağıran `area_client` düğümleri

## Servis tanımı

```
float64 width
float64 height
---
float64 area
bool success
```

**Bonus:** Yanıtta `success` alanı bulunur. `width` veya `height` negatifse sunucu isteği reddeder (`success: false`, `area: 0.0`).

## Derleme

```bash
cd ~/ros2_ws/src
# alan_interfaces ve alan_py klasörleri burada olmalı
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
source install/setup.bash
```

## Çalıştırma

Terminal 1 — sunucu:
```bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py area_server
```

Terminal 2 — istemci:
```bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py area_client 3 4
ros2 run alan_py area_client -3 4   # bonus: reddedilir
```

## ros2 service call ile doğrulama

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 3.0, height: 4.0}"
```

Çıktı:
```
requester: making request: alan_interfaces.srv.RectangleArea_Request(width=3.0, height=4.0)

response:
alan_interfaces.srv.RectangleArea_Response(area=12.0, success=True)
```

Negatif değer ile:
```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: -3.0, height: 4.0}"
```

Çıktı:
```
requester: making request: alan_interfaces.srv.RectangleArea_Request(width=-3.0, height=4.0)

response:
alan_interfaces.srv.RectangleArea_Response(area=0.0, success=False)
```

## Ekran görüntüsü

![Terminal çıktısı](terminal.png)
![Terminal çıktısı 2](terminal2.png)
![Terminal çıktısı 2](terminal2.png)
