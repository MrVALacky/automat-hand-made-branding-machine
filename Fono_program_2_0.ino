#include <stdio.h>
#include <Servo.h>
#include <AccelStepper.h>

#define zaro_elem_pin 10
#define zaro_elem_nyitott 10
#define zaro_elem_zart 60
#define zaro_elem_ido 750

#define muradai_motor_step_pin 8 //kék
#define muradai_motor_dir_pin 7 //sárga
#define muradai_speed 30
#define noise_wait 5

#define kiemelo_motor_step_pin 5 //kék
#define kiemelo_motor_dir_pin 4 //sárga
#define kiemelo_elmozdulas 1493//Ellenörzés bekötes előjele
#define kiemelo_felhuzas_sebesseg 1000
#define kiemelo_egyeb_sebesseg 1200

#define Hall_sensor_tobb_poz 3 
#define Hall_sensor_egy_poz 2  

#define vege_lampa 13
//Python alá kimenete

unsigned int lepes_szam = 10;//Hány teljes ciklust kell megtennie ahoz hogy megfelelő hosszú legyen a fonat
char mozgas_palya_eltolas =  0  ;//Ez mindig pozitív vagy 0
char mozgas_palya[][2] =  {{1,9},{10,18},{5,15},{14,6}, {9,1},{18,10},{15,5},{6,14}}  ;//Első koordináta honnan majd hova

//eddig

AccelStepper kiemelo_motor(AccelStepper::DRIVER, kiemelo_motor_step_pin, kiemelo_motor_dir_pin);
AccelStepper muradai_motor(AccelStepper::DRIVER, muradai_motor_step_pin, muradai_motor_dir_pin);
Servo zaro_elem_motor;


void setup() {
  // Pin kiosztás
  kiemelo_motor.setMaxSpeed(kiemelo_egyeb_sebesseg);// 1 lépés 1,8° 
  kiemelo_motor.setAcceleration(kiemelo_egyeb_sebesseg);
  kiemelo_motor.setMinPulseWidth(5);
  muradai_motor.setMaxSpeed(600);// 1 lépés 0,9° 
  muradai_motor.setSpeed(muradai_speed);
  pinMode(Hall_sensor_tobb_poz,INPUT);
  pinMode(Hall_sensor_egy_poz,INPUT);
  pinMode(vege_lampa,OUTPUT);//Beépített led lefutás után villogjon.
  zaro_elem_motor.attach(zaro_elem_pin);
  delay(5000);//Legyen idő csatlakoztatni a nagy tápot

  //Kezdeti mozgatás pozicionalas
  zaro_elem_motor.write(zaro_elem_nyitott);
  delay(zaro_elem_ido);

  kiemelo_motor.move(kiemelo_elmozdulas);//Felemelem
  kiemelo_motor.runToPosition();
  
  char noise_deff = 3;
  while(noise_deff > 0){
    muradai_motor.runSpeed();
    if (digitalRead(Hall_sensor_egy_poz) == LOW){
      noise_deff = noise_deff - 1;
      if(noise_deff > 0){
        delay(noise_wait);
      }
    }else{
      noise_deff = 3;
    }
  }
  muradai_motor.stop(); // Stop as fast as possible: sets new target

  
}

void szalkiemelo_pozicionalas(char kezdo, char veg){
  //Kiszámolom a kettő utat majd megnézem a rövidebbnél hogy helyezkedik el a kezdő és a vég pozíció.
  char ut_1 = abs(veg - kezdo);
  char ut_2 = 18 - ut_1;
  char poz_szam;
  if(ut_1 < ut_2){
    if(kezdo < veg){
      muradai_motor.setSpeed(muradai_speed);
    }else{
      muradai_motor.setSpeed(-1*muradai_speed);
    }
    poz_szam = ut_1;
  }else{
    if(kezdo < veg){
      muradai_motor.setSpeed(-1*muradai_speed);
    }else{
      muradai_motor.setSpeed(muradai_speed);
    }
    poz_szam = ut_2;
  }
  char noise_deff = 3;
  while((digitalRead(Hall_sensor_tobb_poz) == LOW)){
    muradai_motor.runSpeed();  
  }
  while(poz_szam > 0){//Forgatom amíg a kivánt pozíciónál nem vagyok
    muradai_motor.runSpeed();
    if((digitalRead(Hall_sensor_tobb_poz) == LOW)){
        if(noise_deff > 0) {
          noise_deff = noise_deff - 1;
          if(noise_deff == 0){
            poz_szam = poz_szam - 1;
          }else{
            delay(noise_wait);
          }
        }
    }else{
      noise_deff = 3;
    }
  }
  muradai_motor.stop(); // Stop as fast as possible: sets new target
}

unsigned int i = 0;  // put your main code here, to run repeatedly:
void loop() {
   if(i < lepes_szam){
    for(unsigned char j = 0; j < sizeof(mozgas_palya) / sizeof(mozgas_palya[0]); j++){
      kiemelo_motor.setMaxSpeed(kiemelo_egyeb_sebesseg);// 1 lépés 1,8° 
      kiemelo_motor.setAcceleration(kiemelo_egyeb_sebesseg);

      kiemelo_motor.move(-1 * kiemelo_elmozdulas);//Leteszem
      kiemelo_motor.runToPosition();

      zaro_elem_motor.write(zaro_elem_zart);//Bezárom a szálat
      delay(zaro_elem_ido);

      kiemelo_motor.setMaxSpeed(kiemelo_felhuzas_sebesseg);// 1 lépés 1,8° 
      kiemelo_motor.setAcceleration(kiemelo_felhuzas_sebesseg);

      kiemelo_motor.move(kiemelo_elmozdulas);//Felemelem
      kiemelo_motor.runToPosition();
      
      szalkiemelo_pozicionalas(mozgas_palya[j][0],mozgas_palya[j][1]); // felemelt szál az új pozícióhoz
      
      kiemelo_motor.setMaxSpeed(kiemelo_egyeb_sebesseg);// 1 lépés 1,8° 
      kiemelo_motor.setAcceleration(kiemelo_egyeb_sebesseg);

      kiemelo_motor.move(-1*kiemelo_elmozdulas);//Leteszem
      kiemelo_motor.runToPosition();

      zaro_elem_motor.write(zaro_elem_nyitott);//Elengedem a szálat
      delay(zaro_elem_ido);

      kiemelo_motor.setMaxSpeed(kiemelo_felhuzas_sebesseg);// 1 lépés 1,8° 
      kiemelo_motor.setAcceleration(kiemelo_felhuzas_sebesseg);

      kiemelo_motor.move(kiemelo_elmozdulas);//Felemelem
      kiemelo_motor.runToPosition();

      if(j < (sizeof(mozgas_palya) / sizeof(mozgas_palya[0]))-1){//Folytonosságra ügyelve a következő száláthelyezéshez forgatom a kart.
        szalkiemelo_pozicionalas(mozgas_palya[j][1],mozgas_palya[j+1][0]); 
      }else{
        szalkiemelo_pozicionalas(mozgas_palya[j][1],mozgas_palya[0][0]);
      }

       //mozgas palya frissitése
      if (mozgas_palya_eltolas != 0){
        mozgas_palya[j][0] = mozgas_palya[j][0] - mozgas_palya_eltolas;
        if (mozgas_palya[j][0] <= 0){ 
          mozgas_palya[j][0] = mozgas_palya[j][0] + 18;
        }
        mozgas_palya[j][1] = mozgas_palya[j][1] - mozgas_palya_eltolas;
        if (mozgas_palya[j][1] <= 0){ 
          mozgas_palya[j][1] = mozgas_palya[j][1] + 18;
        }
      }
    }
    i = i + 1;
  }else{
  while(i >= lepes_szam){
    digitalWrite(13,HIGH);
    delay(500);
    digitalWrite(13,LOW);
    delay(500);
  }
  }
}
