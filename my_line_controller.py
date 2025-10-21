from controller import Robot
import math

def run_robot(robot):

    time_step= 64
    max_speed= 3.14
    
    #motor
    left_motor = robot.getMotor('left wheel motor')
    right_motor = robot.getMotor('right wheel motor')
    left_motor.setPosition(float('inf'))
    right_motor.setPosition(float('inf'))
    left_motor.setVelocity (0.0)
    right_motor.setVelocity (0.0)
    
    #sensores
    left_ir = robot.getDistanceSensor('ir0')
    left_ir.enable(time_step)
    
    right_ir = robot.getDistanceSensor('ir1')
    right_ir.enable(time_step)
    
   
    # Step simulation
    while robot.step(time_step) != -1:
    
    #read the infrared sensor
        left_ir_value = left_ir.getValue()
        right_ir_value = right_ir.getValue()
        
        print("left: {} right: {}".format(left_ir_value, right_ir_value))
        
        left_speed = max_speed
        right_speed = max_speed
        
        if (left_ir_value > right_ir_value) and (6 < left_ir_value < 15):
            print("Go left")
            left_speed = -max_speed
        elif (right_ir_value > left_ir_value) and (6 < right_ir_value < 15):
            print("Go right")
            left_speed = -max_speed
        
        left_motor.setVelocity(left_speed)
        right_motor.setVelocity(right_speed)
        
if __name__ == "__main__":
        my_robot = Robot()
        run_robot(my_robot)