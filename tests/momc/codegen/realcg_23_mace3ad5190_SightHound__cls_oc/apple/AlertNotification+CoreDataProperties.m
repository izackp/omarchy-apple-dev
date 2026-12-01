//
//  AlertNotification+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "AlertNotification+CoreDataProperties.h"

@implementation AlertNotification (CoreDataProperties)

+ (NSFetchRequest<AlertNotification *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"AlertNotification"];
}

@dynamic createdAt;
@dynamic hasSeen;
@dynamic message;
@dynamic uid;
@dynamic userInfo_s;
@dynamic cameraClip;

@end
