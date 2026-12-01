//
//  CameraClipManaged+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "CameraClipManaged+CoreDataProperties.h"

@implementation CameraClipManaged (CoreDataProperties)

+ (NSFetchRequest<CameraClipManaged *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"CameraClipManaged"];
}

@dynamic name;
@dynamic objectIds;
@dynamic recordBeginA;
@dynamic recordBeginB;
@dynamic recordEndA;
@dynamic recordEndB;
@dynamic thumbTimeA;
@dynamic thumbTimeB;
@dynamic thumbUrl;
@dynamic time;
@dynamic alert;

@end
