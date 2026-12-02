#include <iostream>
#include <memory>
#include <ur_client_library/log.h>
#include <ur_client_library/ur/dashboard_client.h>

using namespace urcl;

const std::string ROBOT_IP = "192.168.0.2";
const std::string PROGRAM = "/programs/remote_control.urp";

int main(int argc, char* argv[])
{
  std::string robot_ip = ROBOT_IP;
  std::string program = PROGRAM;

  if (argc > 2)
  {
    robot_ip = std::string(argv[1]);
    program = std::string(argv[2]);
  }

  urcl::setLogLevel(urcl::LogLevel::INFO);

  auto p_dashboard = std::make_unique<DashboardClient>(
      robot_ip, DashboardClient::ClientPolicy::G5);

  // connect to dashboard
  if (!p_dashboard->connect())
  {
    URCL_LOG_ERROR("Could not connect to dashboard");
    return 1;
  }

  // put into defined starting state: power off
  if (!p_dashboard->commandPowerOff())
  {
    URCL_LOG_ERROR("Could not send Power Off command");
    return 1;
  }
  p_dashboard->commandCloseSafetyPopup();

  // power on
  if (!p_dashboard->commandPowerOn())
  {
    URCL_LOG_ERROR("Could not send Power On command");
    return 1;
  }

  // release brakes
  if (!p_dashboard->commandBrakeRelease())
  {
    URCL_LOG_ERROR("Could not send BrakeRelease command");
    return 1;
  }

  auto response = p_dashboard->commandLoadProgramWithResponse(program);
  std::cout << response.message << std::endl;

  if (!p_dashboard->commandPlay())
  {
    URCL_LOG_ERROR("Could not send Play command");
    return 1;
  }

  std::cout << "playing UR Cap Remote Control Program" << std::endl;

  p_dashboard->disconnect();
}
