//
//  User+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "User+CoreDataProperties.h"

@implementation User (CoreDataProperties)

+ (NSFetchRequest<User *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"User"];
}

@dynamic blinqPoints;
@dynamic email;
@dynamic firstName;
@dynamic hasShownSplashScreen;
@dynamic identifier;
@dynamic lastName;
@dynamic passwordSet;

@end
