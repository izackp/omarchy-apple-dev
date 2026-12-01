//
//  AccessToken+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "AccessToken+CoreDataProperties.h"

@implementation AccessToken (CoreDataProperties)

+ (NSFetchRequest<AccessToken *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"AccessToken"];
}

@dynamic refreshToken;
@dynamic token;

@end
