//
//  Crop+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Crop+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Crop (CoreDataProperties)

+ (NSFetchRequest<Crop *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) float aspect;
@property (nonatomic) float bottomRightX;
@property (nonatomic) float bottomRightY;
@property (nonatomic) BOOL hasSet;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) int32_t rotation;
@property (nonatomic) float topLeftX;
@property (nonatomic) float topLeftY;
@property (nullable, nonatomic, retain) ProductNode *productNode;

@end

NS_ASSUME_NONNULL_END
