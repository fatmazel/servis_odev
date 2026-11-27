import rclpy
from rclpy.node import Node

from alan_interfaces.srv import RectangleArea


class AreaServer(Node):

    def __init__(self):
        super().__init__('area_server')
        self.srv = self.create_service(
            RectangleArea, 'rectangle_area', self.callback)
        self.get_logger().info('rectangle_area servisi hazir.')

    def callback(self, request, response):
        # Bonus: negatif degerler reddedilir
        if request.width < 0 or request.height < 0:
            response.area = 0.0
            response.success = False
            self.get_logger().warn(
                f'Reddedildi: width={request.width}, height={request.height}')
            return response

        response.area = request.width * request.height
        response.success = True
        self.get_logger().info(
            f'Istek: width={request.width}, height={request.height} '
            f'-> area={response.area}')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = AreaServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
