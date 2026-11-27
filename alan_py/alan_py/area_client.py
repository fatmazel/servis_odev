import sys

import rclpy
from rclpy.node import Node

from alan_interfaces.srv import RectangleArea


class AreaClient(Node):

    def __init__(self):
        super().__init__('area_client')
        self.cli = self.create_client(RectangleArea, 'rectangle_area')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servis bekleniyor...')

    def send_request(self, width, height):
        req = RectangleArea.Request()
        req.width = width
        req.height = height
        future = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        return future.result()


def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print('Kullanim: ros2 run alan_py area_client <width> <height>')
        rclpy.shutdown()
        return

    try:
        width = float(sys.argv[1])
        height = float(sys.argv[2])
    except ValueError:
        print('Hata: width ve height sayi olmali.')
        rclpy.shutdown()
        return

    node = AreaClient()
    response = node.send_request(width, height)

    if response.success:
        node.get_logger().info(
            f'Sonuc: {width} x {height} = {response.area}')
    else:
        node.get_logger().error(
            'Istek reddedildi: negatif deger gonderilemez.')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
