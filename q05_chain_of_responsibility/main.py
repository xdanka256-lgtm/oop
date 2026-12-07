from logger import LogLevel, ConsoleLogger, FileLogger, SMSLogger

console = ConsoleLogger(LogLevel.INFO)
file = FileLogger(LogLevel.ERROR)
sms = SMSLogger(LogLevel.FATAL)

console.set_next(file)
file.set_next(sms)

console.handle(LogLevel.INFO, 'User logged in successfully')
console.handle(LogLevel.ERROR, 'User logged in unsuccessfully')
console.handle(LogLevel.FATAL, 'User tried hacking his way in')