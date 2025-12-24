import sys, os

class Methods:
    def clear( self ) -> None:
        os.system( 'cls' if os.name == 'nt' else 'clear' )
        
        print( '\t=> q: quit | d: seconds to days | h: seconds to hours | m: seconds to minutes | s: seconds to seconds | c: clear screen' )

        return

    def quit( self ) -> None:
        print( '\n--> Exiting...' )
        sys.exit( 1 )


class Converter:
    def convert_to( self, choice: str, seconds ) -> None:
        time: str = ''

        if choice == 'd':
            time = self.seconds_to_days( seconds )
        elif choice == 'h':
            time = self.seconds_to_hours( seconds )
        elif choice == 'm':
            time = self.seconds_to_minutes( seconds )
        elif choice == 's':
            time = self.seconds_to_seconds( seconds )
        
        print( time )

        return

    def seconds_to_days( self, seconds: int ) -> str:
        days: int = seconds // 86400
        rest: int = seconds % 86400

        hours: int = rest // 3600
        rest = rest % 3600

        minutes: int = rest // 60
        rest = rest % 60

        return f'\n->> { days } d  { hours } h  { minutes } min  { rest } s\n'

    def seconds_to_hours( self, seconds: int ) -> str:
        hours: int = seconds // 3600
        rest: int = seconds % 3600

        minutes: int = rest // 60
        rest = rest % 60

        return f'\n->> { hours } h  { minutes } min  { rest } s\n'

    
    def seconds_to_minutes( self, seconds: int ) -> str:
        minutes: int = seconds // 60
        rest: int = seconds % 60

        return f'\n->> { minutes } min  { rest } s\n'

    def seconds_to_seconds( self, seconds: int ) -> str:
        # makan 3andi mydar...
        return f'\n->> { seconds } s\n'

f: Methods = Methods()

def main() -> None:
    f.clear()

    converter: Converter = Converter()

    while True:
        choice: str = input( '==> ' ).replace( ' ', '' ).lower()

        if choice == 'q':
            f.quit()
        elif choice == 'c':
            f.clear()
        elif choice == 'd' or choice == 'h' or choice == 'm' or choice == 's':
            try:
                seconds: int = int( input( '>=> Enter time in seconds: ' ).replace( ' ', '' ).lower() )

                converter.convert_to( choice, seconds )
            except ValueError:
                print( '--> Please enter a number...\n' )
                continue

        elif choice == '':
            continue
        else:
            print( f'--> { choice } is unknown...' )
            continue


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        f.quit() 
