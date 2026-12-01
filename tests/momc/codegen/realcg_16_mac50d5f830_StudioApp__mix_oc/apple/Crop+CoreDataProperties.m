//
//  Crop+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Crop+CoreDataProperties.h"

@implementation Crop (CoreDataProperties)

+ (NSFetchRequest<Crop *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Crop"];
}

@dynamic aspect;
@dynamic bottomRightX;
@dynamic bottomRightY;
@dynamic hasSet;
@dynamic identifier;
@dynamic rotation;
@dynamic topLeftX;
@dynamic topLeftY;
@dynamic productNode;

@end
